def calculate_slope(x1, y1, x2, y2):
    """
    두 점 사이의 기울기를 계산합니다. 분모가 0이 되는 것을 방지합니다.
    """
    if x2 - x1 == 0:
        return 999.0  # 수직선에 가까운 경우 높은 값 반환
    return (y2 - y1) / (x2 - x1)