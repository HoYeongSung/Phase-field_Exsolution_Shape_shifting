# src/phasefield/cahn_hilliard.py

"""
Cahn–Hilliard 방정식을 이용한 기본 phase-field 시뮬레이션 모듈.

현재 단계(1단계)에서는 함수 시그니처와 전체 구조만 잡아두고,
2단계에서 실제 수치해석(이산화, 시간 전진)을 채워 넣을 예정.
"""

from dataclasses import dataclass
import numpy as np

@dataclass
class CahnHilliardParams:
    nx: int = 128   # x 방향 격자 수
    ny: int = 128   # y 방향 격자 수
    dx: float = 1.0 # 격자 간격
    dy: float = 1.0
    dt: float = 0.01  # 시간 스텝
    mobility: float = 1.0
    kappa: float = 1.0  # gradient energy 계수
    total_time: float = 1.0

class CahnHilliardSimulator:
    def __init__(self, params: CahnHilliardParams):
        self.params = params
        self.c = self._init_field()

    def _init_field(self) -> np.ndarray:
        """
        초기 조성 필드를 생성.
        예: 평균 0.5 근처의 랜덤 노이즈.
        """
        p = self.params
        field = 0.5 + 0.01 * (np.random.rand(p.nx, p.ny) - 0.5)
        return field

    def step(self):
        """
        시간 스텝을 한 번 진행.
        2단계에서 Cahn–Hilliard 이산화 방정식을 여기에 구현할 예정.
        """
        # TODO: Cahn–Hilliard update 식 구현
        pass

    def run(self, n_steps: int):
        """
        n_steps 만큼 시뮬레이션을 진행.
        """
        for _ in range(n_steps):
            self.step()
