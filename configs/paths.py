"""Central path definitions for the LPBD project.

All absolute paths are derived from PROJECT_ROOT so the repository stays
relocatable.  Import from this module instead of recomputing paths in
individual scripts.
"""

from pathlib import Path

PROJECT_ROOT: Path = Path(__file__).resolve().parents[1]

SRC_ROOT: Path = PROJECT_ROOT / "src"

SAM3_ROOT: Path = PROJECT_ROOT / "external" / "sam3"

SAM3_DATA: Path = PROJECT_ROOT / "data" / "processed" / "sam3_ftw"

SAM3_BASE_CKPT: Path = PROJECT_ROOT / "models" / "pretrained" / "sam3" / "sam3.pt"

DEFAULT_OUTPUT_DIR: Path = PROJECT_ROOT / "outputs" / "sam3_ftw_testset_eval"
