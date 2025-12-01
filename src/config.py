# src/config.py

"""
프로젝트 전체에서 공통으로 사용할 설정/파라미터를 모아두는 파일.
1단계에서는 아주 간단하게만 써두고, 나중에 물성/시뮬레이션 파라미터 추가할 예정.
"""

import pathlib

# 프로젝트 루트 경로 (이 파일 기준으로 계산)
ROOT_DIR = pathlib.Path(__file__).resolve().parents[1]

DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
OUTPUT_DATA_DIR = DATA_DIR / "output"

# 나중에 time step, grid size, 물성 값 등도 여기에 둘 수 있음
