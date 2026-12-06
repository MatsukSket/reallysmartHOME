from pathlib import Path


BACKEND_DIR = Path(__file__).resolve().parents[2]
PROJECT_ROOT = BACKEND_DIR.parent
RUNTIME_DIR = PROJECT_ROOT / "runtime"
