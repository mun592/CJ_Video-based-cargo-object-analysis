# src/coordinate.py
import cv2
import numpy as np

def convert_to_3d(boxes_2d, M):
    if M is None or not boxes_2d:
        return []

    boxes_3d = []
    for box in boxes_2d:
        x, y, w, h = box
        
        # 1. 2D 박스의 바닥면 중심점 (원근 변환의 기준점)
        pixel_cx = x + (w // 2)
        pixel_cy = y + h
        
        pixel_point = np.array([[[pixel_cx, pixel_cy]]], dtype=np.float32)
        world_point = cv2.perspectiveTransform(pixel_point, M)
        world_x, world_y = world_point[0][0]
        
        # 2. 해당 Y 위치(거리)에서의 픽셀 당 실제 cm 해상도 계산
        # 멀리 갈수록 1픽셀이 차지하는 cm가 커지는 현상을 보정합니다.
        pt_delta = np.array([[[pixel_cx + 10, pixel_cy]]], dtype=np.float32)
        world_delta = cv2.perspectiveTransform(pt_delta, M)[0][0]
        
        # 10픽셀 이동 시 실제 몇 cm 이동했는지 비율 계산
        cm_per_pixel = np.linalg.norm(world_delta - world_point[0][0]) / 10.0
        
        # 3. 실제 크기(cm) 계산
        actual_width = w * cm_per_pixel
        actual_length = h * cm_per_pixel * 0.7  # 세로축 원근 압축률 보정
        actual_height = h * cm_per_pixel * 0.8  # 높이 추정값
        
        # 영상 속 일반적인 택배 상자 크기 필터링 (이상치 제한)
        # 노이즈로 인해 상자가 레일보다 커지는 현상을 원천 차단합니다.
        actual_width = np.clip(actual_width, 15, 45)
        actual_length = np.clip(actual_length, 20, 55)
        actual_height = np.clip(actual_height, 15, 40)

        boxes_3d.append({
            "X": world_x,
            "Y": world_y,
            "Z": 0,
            "W_cm": actual_width,
            "L_cm": actual_length,
            "H_cm": actual_height
        })
        
    return boxes_3d