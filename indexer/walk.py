import os
import shutil

from . import config as cfg


class Walk:
	def __init__(self, targetPath: str) -> None:
		self._targetPath = targetPath
		self._savedFileList = []
		self._currentFileList = []
		self._infofile_path = os.path.join(".", cfg.OUTPUT_DIR, cfg.INFO_FILE)

	def _showProgress(self, file: str):
		screenWidth = shutil.get_terminal_size().columns
		barWidth = round(screenWidth * 0.85) - 20
		omit = " ..." if len(file) > barWidth-10 else ""
		print("\033[1A\033[2K\033[G", end="", flush=True) # Remove 1 Line
		print(f" file: {file[:barWidth-10]}{omit}\n", end="")

	def _listUp(self) -> None:
		for root, _, files in os.walk(self._targetPath):
			for file in files:
				fullPath = os.path.join(root, file)
				_, extension = os.path.splitext(fullPath)
				if extension[1:].lower() not in cfg.SUPPORTED_TYPES: continue
				self._currentFileList.append(fullPath)
				self._showProgress(file)
		with open(self._infofile_path, "w", encoding="utf-8") as infoFile:
			infoFile.write("\n".join(self._currentFileList))

	def _readFile(self) -> None:
		with open(self._infofile_path, "r", encoding="utf-8") as infoFile:
			self._savedFileList = infoFile.read().splitlines() # readlines() contains "\n"

	def walk(self) -> list[str]:
		if os.path.isfile(self._infofile_path):
			self._readFile()
		print(f"\nListing files in {self._targetPath}...\n")
		self._listUp()
		print(" [Done]")
		return self._currentFileList
