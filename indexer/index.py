import json
from pathlib import Path

import config as cfg


class Index:
	def __init__(self):
		self._dict = {}
		self._indexfilePath = Path(cfg.OUTPUT_DIR) / cfg.INDEX_FILE

	def index(self, bigrams: set[str], fileId: int, page: int) -> None:
		# dict = {"ab": {"/path/to/file1": [1, 2, 3], "/path/to/file2": [2, 5]}}
		for chunk in bigrams:
			if chunk in self._dict:
				if fileId in self._dict[chunk]:
					self._dict[chunk][fileId].append(page)
				else:
					self._dict[chunk][fileId] = [page]
			else:
				self._dict[chunk] = {fileId: [page]}

	def save(self):
		with open(self._indexfilePath, "w", encoding="utf-8") as indexFile:
			json.dump(self._dict, indexFile)
		fileSize = self._indexfilePath.stat().st_size
		print(f"File saved to: {self._indexfilePath}")
		print(f" size : {fileSize / (1024 * 1024):.2f} MB\n")
