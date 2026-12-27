import os
import shutil

import pymupdf

from . import config as cfg
from .index import Index
from .normalize import bigrams, normalize


class ScanFile:
	def __init__(self, fileList: list[str]):
		self._index = Index()
		self._dict = {}
		self._fileList = fileList
		self._fileCount = len(self._fileList)
		self._indexfilePath = os.path.join(".", cfg.OUTPUT_DIR, cfg.INDEX_FILE)
		pymupdf.TOOLS.mupdf_display_errors(False) # Silence the error message

	def _scanPdf(self, fileName: str, fileId: int) -> None:
		with pymupdf.open(fileName) as document:
			for page, doc in enumerate(document.pages()):
				blocks = doc.get_text("blocks")
				text = ""
				for block in blocks:
					if block[6] != 0: continue # 0: text block, 1: image block
					text += block[4]
				self._index.index(bigrams(normalize(text)), fileId, page + 1)

	def _scanTxt(self, fileName: str, fileId: int) -> None:
		with open(fileName, "r", encoding="utf-8") as textFile:
			text = textFile.read()
			self._index.index(bigrams(normalize(text)), fileId, 1)

	def _scanFileName(self, fileName: str, fileId: int) -> None:
		text = os.path.basename(fileName)
		self._index.index(bigrams(normalize(text)), fileId, -1)

	def _showProgress(self, count: int):
		screenWidth = shutil.get_terminal_size().columns
		barWidth = round(screenWidth * 0.85) - 20
		percentage = (count + 1) / self._fileCount
		percentHundred = round(percentage*100)
		prog = round(percentage * barWidth)
		rest = barWidth - prog
		text = "#" * prog + " " * rest
		omit = "..." if len(self._fileList[count]) > barWidth-10 else ""
		space = 7 - len(str(count + 1) + str(percentHundred))
		print("\033[1A\033[2K\033[1A\033[2K\033[G", end="", flush=True) # Remove 2 lines
		print(f" scanning: {self._fileList[count][:barWidth-10]}{omit}")
		print(f" {count + 1}/{self._fileCount} ({percentHundred}%){" "*space}[{text}]")

	def start(self) -> None:
		print("\nStart indexing...\n\n")
		for fileId, fileName in enumerate(self._fileList):
			_, extension = os.path.splitext(fileName)
			extension = extension[1:]
			if extension == "pdf":
				self._scanPdf(fileName, fileId)
			elif extension == "txt" or extension == "md":
				self._scanTxt(fileName, fileId)
			self._scanFileName(fileName, fileId)
			self._showProgress(fileId)
		print(" [Done]\n")
		print(f"Successfully indexed {self._fileCount} files.\n")
		self._index.save()
		print('Try searching documents with: search [query]\n')
