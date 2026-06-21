import cv2

def run(frame):
    """
    그레이스케일 변환 및 가우시안 블러로 노이즈를 제거합니다.
    """
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    return blurred