# src/phasefield/free_energy.py

"""
Phase-field 시뮬레이션에서 사용할 '자유에너지' 관련 함수 모음.

1단계에서는 가장 기본적인 double-well potential f(c) = A * c^2 * (1 - c)^2 형태로 시작하고,
나중에 엑솔루션용 자유에너지(용출 금속 상/페로브스카이트 상, pO2 의존성 등)를 여기에 확장할 예정.
"""

import numpy as np

def double_well(c: np.ndarray, A: float = 1.0) -> np.ndarray:
    """
    간단한 double-well 자유에너지 밀도 f(c) = A * c^2 * (1 - c)^2

    Parameters
    ----------
    c : np.ndarray
        조성(농도) 필드, 0~1 사이 값이라고 가정.
    A : float
        potential의 강도.

    Returns
    -------
    np.ndarray
        각 위치에서의 자유에너지 밀도 f(c).
    """
    return A * c**2 * (1 - c)**2
