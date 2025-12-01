# scripts/run_demo.py

"""
프로젝트가 잘 연결되어 있는지 테스트하는 간단한 데모 스크립트.
아직 실제 phase-field 계산은 안 하고,
CahnHilliardSimulator를 생성하고 초기 필드만 한 번 출력해 본다.
"""

import sys
from pathlib import Path

# src 폴더를 import 경로에 추가
ROOT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT_DIR / "src"
sys.path.append(str(SRC_DIR))

from phasefield.cahn_hilliard import CahnHilliardParams, CahnHilliardSimulator

def main():
    params = CahnHilliardParams(nx=64, ny=64)
    sim = CahnHilliardSimulator(params)

    print("초기 필드 shape:", sim.c.shape)
    print("초기 필드 평균:", sim.c.mean())

if __name__ == "__main__":
    main()
