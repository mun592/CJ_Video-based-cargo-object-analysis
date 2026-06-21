import os
import cv2

# 원래 구조 그대로 src 패키지에서 모듈을 불러옵니다.
from src import video_loader
from src import preprocess
from src import line_detector
from src import line_filter
from src import perspective
from src import box_detector
from src import coordinate
from src import visualization

def main():
    # video_loader 호출
    video_path = "videos/train_000.mp4"
    cap = video_loader.load_video(video_path)
    if not cap.isOpened():
        print(f"영상을 열 수 없습니다: {video_path}")
        return

    # 고정된 레일 너비 설정 (62.3cm)
    RAIL_WIDTH_CM = 62.3
    
    # 궤적을 모아둘 데이터 배열
    all_3d_history = []
    frame_idx = 0
    print("영상을 분석하고 있습니다.")

    # 프레임별 처리 루프
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # 1. 전처리 preprocess
        preprocessed = preprocess.run(frame)
        
        # 2. 직선 검출 line_detector
        lines = line_detector.detect(preprocessed)
        
        # 3. 레일 선택 line_filter
        rail = line_filter.filter_rail(lines)
        
        # 4. 원근 변환 (레일 정보를 바탕으로 매트릭스 계산 및 변환)
        M = perspective.get_transform_matrix(rail, RAIL_WIDTH_CM)
        
        # 5. 박스 위치 계산 (2D 윤곽선/바운딩 박스 추출)
        boxes_2d = box_detector.detect_boxes(frame)
        
        # 6. 3D 좌표 계산 (원근 변환 행렬 M과 2D 박스 위치 이용)
        boxes_3d = coordinate.convert_to_3d(boxes_2d, M)
        
        for box in boxes_3d:
            all_3d_history.append({
                "frame": frame_idx,
                "X": box["X"],
                "Y": box["Y"],
                "Z": box["Z"],
                "W_cm": box["W_cm"],  # 👈 이 부분이 누락되어서 에러가 났었습니다!
                "L_cm": box["L_cm"],  # 👈 함께 추가
                "H_cm": box["H_cm"]   # 👈 함께 추가
            })
            
        frame_idx += 1

    cap.release()
    cv2.destroyAllWindows()
    print("영상의 모든 프레임 분석 완료! 3D 가상 공간 재구성을 시작합니다.")

    # [핵심] 영상이 "끝난 후" 단 한 번 최종 3D 재구성 화면 출력
    visualization.render_final_3d(all_3d_history, RAIL_WIDTH_CM)

if __name__ == "__main__":
    main()