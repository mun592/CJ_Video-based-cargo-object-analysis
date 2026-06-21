# src/box_detector.py
import cv2
import numpy as np

def detect_boxes(frame):
    # 영상에서 컨베이어 벨트와 상자가 움직이는 주요 관심 영역(ROI)만 잘라서 처리
    # 이렇게 하면 좌우 외곽의 노이즈 때문에 생기는 유령 상자들이 사라집니다.
    h_img, w_img, _ = frame.shape
    mask = np.zeros_like(frame[:, :, 0])  # cv2를 np로 변경!
    
    # 레일 주변 영역만 흰색으로 채운 마스크 생성 (기존 코드 그대로 유지)
    poly_pts = np.array([[w_img*0.2, h_img], [w_img*0.8, h_img], [w_img*0.6, h_img*0.2], [w_img*0.4, h_img*0.2]], dtype=np.int32)
    cv2.fillPoly(mask, [poly_pts], 255)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # 적응형 이진화 또는 엣지를 활용해 상자 경계선 강조
    thresh = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2)
    thresh = cv2.bitwise_and(thresh, mask) # 마스크 적용

    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    boxes_2d = []
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        # 너무 작거나(노이즈), 너무 거대한 외곽선 제외
        if 30 < w < 300 and 30 < h < 300:
            boxes_2d.append([x, y, w, h])
            
    return boxes_2d