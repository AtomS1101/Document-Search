#!/usr/bin/env python3
import os
import sys

import config as cfg
from indexer.scanfile import ScanFile
from indexer.walk import Walk
from search import search
from setscript import setscript


def buildIndex(targetPath: str) -> None:
	os.system("cls" if os.name == "nt" else "clear")
	os.makedirs(cfg.OUTPUT_DIR, exist_ok=True)
	walk = Walk(targetPath)
	fileList = walk.walk()
	scan = ScanFile(fileList)
	scan.start()
	setscript(targetPath)

if __name__ == "__main__":
	if len(sys.argv) == 1:
		if os.path.isfile(os.path.join(cfg.OUTPUT_DIR, "localserver.py")):
			pass
	elif sys.argv[1] == "-b":
		if len(sys.argv) < 3:
			print("No target directory given")
			sys.exit()
		buildIndex(sys.argv[2])
	else:
		search(sys.argv[1], True)
