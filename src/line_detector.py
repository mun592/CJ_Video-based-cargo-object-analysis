import cv2
import numpy as np

def detect(preprocessed_frame):
    """
    Canny Edge 검출 후 HoughLinesP를 이용해 이미지 내의 모든 직선을 찾습니다.
    """
    # 에지 검출 (임계값은 영상에 맞게 조절 필요)
    edges = cv2.Canny(preprocessed_frame, 50, 150)
    
    # 확률적 허프 변환으로 직선 검출
    lines = cv2.HoughLinesP(
        edges, 
        rho=1, 
        theta=np.pi/180, 
        threshold=50, 
        minLineLength=100, 
        maxLineGap=50
    )
    return lines