# src/visualization.py
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

def render_final_3d(history_3d, rail_width_cm):
    if not history_3d:
        print("재구성할 3D 데이터가 없습니다.")
        return

    fig = plt.figure(figsize=(11, 9))
    ax = fig.add_subplot(111, projection='3d')
    ax.set_title("Real-scale Conveyor Rail 3D Simulation", fontsize=14, fontweight='bold')
    
    # 컨베이어 공간 크기에 딱 맞춘 축 스케일링 설정
    ax.set_xlim(-40, 100)   
    ax.set_ylim(0, 500)     # 레일 깊이 5미터
    ax.set_zlim(0, 80)      
    
    ax.set_xlabel('X (Width - cm)')
    ax.set_ylabel('Y (Conveyor Line - cm)')
    ax.set_zlabel('Z (Height - cm)')

    # 1. 3D 평면에 가상 레일 설치
    rail_length = 500
    ax.plot([0, 0], [0, rail_length], [0, 0], color='#333333', linewidth=5, label='Left Rail')
    ax.plot([rail_width_cm, rail_width_cm], [0, rail_length], [0, 0], color='#333333', linewidth=5, label='Right Rail')

    # 2. 동일한 상자가 여러 프레임에 걸쳐 누적된 것을 솎아내어 연속적인 배치로 유도
    placed_y_centers = []
    min_gap_cm = 45  # 상자 간의 최소 간격 유효성 필터 (cm)

    for box in history_3d:
        x, y, z = box["X"], box["Y"], box["Z"]
        w, l, h = box["W_cm"], box["L_cm"], box["H_cm"]

        # 레일 안쪽(X 공간)에 정상적으로 존재하는 상자들만 필터링
        if -15 < x < 80 and 10 < y < 480:
            # 기존에 이미 배치한 상자의 위치와 Y축(레일 이동 방향)으로 너무 가깝다면 생략
            if any(abs(y - py) < min_gap_cm for py in placed_y_centers):
                continue
                
            placed_y_centers.append(y)

            # Matplotlib bar3d를 그리기 위해 좌측 하단 구석 시작점(x, y)으로 변환
            start_x = x - (w / 2)
            start_y = y - (l / 2)
            
            # 박스들이 순서대로 흘러가는 모습을 입체 블록으로 렌더링
            ax.bar3d(start_x, start_y, z, w, l, h, 
                     color='#E6A817', edgecolor='#996600', alpha=0.9)

    ax.view_init(elev=25, azim=-55)  # 입체감이 가장 잘 보이는 쿼터뷰 각도로 고정
    ax.legend(loc='upper right')
    print("💡 3D 시뮬레이션 공간 재구성이 성공적으로 완료되었습니다!")
    plt.show()