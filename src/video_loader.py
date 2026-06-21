import cv2

def load_video(video_path):
    """
    영상을 불러와 cv2.VideoCapture 객체를 반환합니다.
    """
    cap = cv2.VideoCapture(video_path)
    return cap