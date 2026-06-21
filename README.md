# 📦 컨테이너 내부 3D 객체 위치 추적 시스템 (demo)

이 프로젝트는 컨테이너 내부 영상에서 레일(직선)을 검출하고 원근 변환(Bird's Eye View)을 거쳐, 내부 박스 객체의 2D 이미지 좌표를 실제 3D 공간 좌표 $(x, y, z)$로 변환 및 시각화하는 시스템입니다.

---

## 📂 프로젝트 구조 (Directory Structure)

```text
demo.zip
├── main.py
├── src/
│   ├── video_loader.py
│   ├── preprocess.py
│   ├── line_detector.py
│   ├── line_filter.py
│   ├── perspective.py
│   ├── box_detector.py
│   ├── coordinate.py
│   ├── visualization.py
│   └── utils.py
└── README.md
```

## ⚙️ 파일별 역할 및 핵심 기능 (Modules & Features)
📌 main.py
역할: 전체 흐름 제어

핵심 기능: 전체 프로세스(Pipeline) 총괄 실행 및 종료 처리 (복잡한 계산 지양)

데이터 흐름: 영상 경로 ➡️ 화면 출력

📌 video_loader.py
역할: 영상 입출력 담당

핵심 기능: VideoCapture 생성, 프레임 읽기, FPS 및 해상도 확인, 비디오 종료 여부 판단

데이터 흐름: Video Path ➡️ Frame

📌 preprocess.py
역할: 영상 전처리 (Hough Transform 성능 향상)

핵심 기능: Gray Scale 변환, Gaussian Blur 노이즈 제거, Canny Edge 윤곽선 추출, ROI(컨테이너 내부) 지정을 통한 외곽 영역 제거

데이터 흐름: BGR Frame ➡️ ROI Edge Image

📌 line_detector.py
역할: 직선 검출

핵심 기능: 확률적 허프 변환(HoughLinesP) 기반 복수의 직선 후보군 추출 (선 종류 판단 및 필터링 없음)

데이터 흐름: Edge Image ➡️ Lines List

📌 line_filter.py
역할: 필요한 레일 선별

핵심 기능: 검출된 선들의 기울기 계산, 좌/우측 레일 후보군 분류, 짧은 노이즈 선 제거, 평균 직선 계산을 통한 최종 좌우 레일 결정

데이터 흐름: Lines List ➡️ Left / Right Rail

📌 perspective.py
역할: 원근 정보 처리 및 변환

핵심 기능: 좌우 레일의 교점을 활용한 소실점(Vanishing Point) 계산, Homography 행렬 추출, 탑다운 뷰(Bird's Eye View) 생성

데이터 흐름: Left / Right Rail ➡️ Bird's Eye View

📌 box_detector.py
역할: 박스 객체 위치 검출

핵심 기능: 영상처리 기법(Threshold, Contour, Bounding Box) 또는 AI 모델(YOLO, ONNX)을 이용한 내부 객체 타겟팅

데이터 흐름: Frame ➡️ Box 정보 (중심점 x, y, 폭, 높이)

📌 coordinate.py 🌟 가장 중요
역할: 2D 이미지 좌표를 3D 공간 좌표로 변환

핵심 기능: 소실점과 Bird's Eye View 정보를 바탕으로 2D 픽셀 좌표를 실제 컨테이너 내부 3D 공간 좌표 (x: 좌우, y: 깊이, z: 높이)로 연산

데이터 흐름: Rail, Box 중심점, 소실점 ➡️ Real Coordinate (x, y, z)

📌 visualization.py
역할: 시각화 및 결과 출력

핵심 기능: 원본 프레임 위에 검출된 레일, 소실점, Bounding Box, 중심점 표시 및 가독성 높은 3D 거리 정보(예: 1.25m, 3.14m, 0.5m) 오버레이 출력

데이터 흐름: Frame + Data ➡️ Rendered Frame

📌 utils.py
역할: 공통 유틸리티 함수 모음

핵심 기능: 선분 길이 및 거리 계산, 직선 교점 계산, 데이터 평균 필터링, 좌표 클리핑, 벡터 연산 등 타 모듈에서 자주 쓰이는 수학적 기능 공통화


🔄 데이터 흐름도 (Data Flow)
프로그램 실행 시 데이터는 아래와 같은 파이프라인을 거쳐 순차적으로 처리됩니다.
[ main.py ] (전체 프로세스 제어)
            │
            ▼
   [ video_loader.py ]  ──── (프레임 읽기)
            │
            ▼
    [ preprocess.py ]   ──── (노이즈 제거, ROI 설정)
            │
            ▼
  [ line_detector.py ]  ──── (허프 변환 직선 추출)
            │
            ▼
    [ line_filter.py ]  ──── (좌/우 최종 레일 선별)
            │
            ▼
   [ perspective.py ]   ──── (소실점 계산 및 Bird's Eye View 변환)
         │      │
         │      └─► [Bird's Eye View 데이터] ──┐
         ▼                                     ▼
  [ box_detector.py ]   ───► (박스 검출) ──► [ coordinate.py ] (3D 좌표 계산)
                                                   │
                                                   ▼
                                         [ visualization.py ] (화면 출력)