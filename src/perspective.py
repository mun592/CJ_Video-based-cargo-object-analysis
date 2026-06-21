# src/perspective.py
import cv2
import numpy as np

def get_transform_matrix(rail, rail_width_cm, is_straight_view=True):
    """
    is_straight_view=True: train_001 / image.jpg (정면 뷰)
    is_straight_view=False: train_000 (비스듬한 뷰)
    """
    if is_straight_view:
        # train_001.mp4 및 image.jpg 기준 레일 안쪽 네 모서리 픽셀 좌표
        src_pts = np.array([
            [493, 1000],  # 좌측 하단 (카메라와 가장 가까운 곳)
            [715, 1000],  # 우측 하단
            [613, 290],   # 좌측 상단 (컨테이너 내부 먼 곳)
            [696, 290]    # 우측 상단
        ], dtype=np.float32)
    else:
        # train_000.mp4 기준 비스듬한 뷰 픽셀 좌표
        src_pts = np.array([
            [350, 950],   # 좌측 하단
            [510, 950],   # 우측 하단
            [518, 410],   # 좌측 상단
            [615, 410]    # 우측 상단
        ], dtype=np.float32)

    # 변환 후의 실제 3D 바닥 평면 좌표 (단위: cm)
    # 컨베이어 레일의 총 길이를 약 500cm(5m)로 잡고 직사각형 평면으로 펼칩니다.
    dst_pts = np.array([
        [0, 0], 
        [rail_width_cm, 0], 
        [0, 500], 
        [rail_width_cm, 500]
    ], dtype=np.float32)

    M = cv2.getPerspectiveTransform(src_pts, dst_pts)
    return M