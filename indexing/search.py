import json
import os

from . import config as cfg
from .normalize import bigrams, normalize


def search(query) -> None:
	if len(query) < 2:
		print("Query must be at least 2 characters.")
		return
	normalizedQuery = normalize(query)
	queryBigram = bigrams(normalizedQuery)
	with open(os.path.join(cfg.OUTPUT_DIR, cfg.INDEX_FILE), "r", encoding="utf-8") as file:
		data = json.load(file)
	filtered = [data[chunk] for chunk in queryBigram if chunk in data]
	if not filtered:
		print("No results found.")
		return
	candidatesFile = set(filtered[0]).intersection(*filtered[1:])
	validPages = {}
	for cand in candidatesFile:
		sameChunkList = []
		for i in range(len(filtered)):
			sameChunkList.append(filtered[i][cand])
		validPages[cand] =  set(sameChunkList[0]).intersection(*sameChunkList[1:])
	fileList = []
	with open(os.path.join(".", cfg.OUTPUT_DIR, cfg.INFO_FILE), "r", encoding="utf-8") as infoFile:
		fileList = infoFile.read().splitlines() # readlines() contains "\n"
	hitCount = 0
	for fileId in sorted(validPages, key=int):
		for page in sorted(validPages[fileId]):
			hitCount += 1
			pageInfo = f"Page {page:<4} in " if page >= 0 else "File name of "
			print(f" {hitCount:<5}: {pageInfo}{fileList[int(fileId)]}")
	print(f"  {hitCount} results hit.")
