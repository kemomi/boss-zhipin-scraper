#!/usr/bin/env python3
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / "scripts" / "boss_cdp_raw.py"

if not SCRIPTS.exists():
    raise SystemExit("找不到 scripts/boss_cdp_raw.py")

sys.path.insert(0, str(SCRIPTS.parent))
runpy.run_path(str(SCRIPTS), run_name="__main__")
