import shutil
from pathlib import Path

import config as cfg


def setscript(path: str) -> None:
	localserver = Path("localserver")
	outputPath  = Path(cfg.OUTPUT_DIR)
	shutil.copy(localserver / "index.html",     outputPath / "index.html")
	shutil.copy(localserver / "localserver.py", outputPath / "localserver.py")
	linkToTarget = outputPath / "symlink"
	if linkToTarget.is_symlink() or linkToTarget.exists():
		linkToTarget.unlink()
	linkToTarget.symlink_to(Path(path), target_is_directory=True)
