"""Quick verification script: list all cases from inoai_apis.yaml."""

import yaml
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "api_auto_test" / "data" / "inoai_apis.yaml"

with open(DATA_FILE, 'r', encoding='utf-8') as f:
    data = yaml.safe_load(f)

cases = data['cases']
print(f'接口总数: {len(cases)}')
for i, c in enumerate(cases):
    skip_flag = ' [跳过]' if c.get('skip') else ''
    print(f'  {i + 1:02d}. [{c["method"]:6s}] {c["name"]}{skip_flag}')
