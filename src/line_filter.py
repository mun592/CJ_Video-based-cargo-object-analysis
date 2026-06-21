import numpy as np
from src.utils import calculate_slope

def filter_rail(lines):
    """
    검출된 수많은 직선 중 기울기를 기반으로 
    좌측 레일(음의 기울기)과 우측 레일(양의 기울기)을 하나씩 선택합니다.
    """
    if lines is None:
        return None

    left_lines = []
    right_lines = []

    for line in lines:
        x1, y1, x2, y2 = line[0]
        slope = calculate_slope(x1, y1, x2, y2)
        
        # 수평/수직에 가까운 선 제외 (컨베이어 각도 필터링)
        if 0.2 < abs(slope) < 3.0:
            if slope < 0:
                left_lines.append((x1, y1, x2, y2))
            else:
                right_lines.append((x1, y1, x2, y2))

    # 가장 긴 선을 대변 레이어로 선택하거나 평균값을 사용 (여기선 첫 번째 선 선정)
    left_rail = left_lines[0] if left_lines else None
    right_rail = right_lines[0] if right_lines else None

    if left_rail and right_rail:
        return {"left": left_rail, "right": right_rail}
    return None