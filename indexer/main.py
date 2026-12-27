import os
import sys

from . import config as cfg
from .scanfile import ScanFile
from .search import search
from .walk import Walk


def buildIndex(targetPath: str) -> None:
	os.system("cls" if os.name == "nt" else "clear")
	os.makedirs(cfg.OUTPUT_DIR, exist_ok=True)
	walk = Walk(targetPath)
	fileList = walk.walk()
	scan = ScanFile(fileList)
	scan.start()

if __name__ == "__main__":
	if len(sys.argv) == 1:
		print("No option or query given")
	elif sys.argv[1] == "-b":
		if len(sys.argv) < 3:
			print("No target directory given")
			sys.exit()
		buildIndex(sys.argv[2])
	else:
		search(sys.argv[1])
