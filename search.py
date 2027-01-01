import json
from pathlib import Path

import config as cfg
from indexer.normalize import bigrams, normalize


def search(query: str, log: bool=False) -> list:
	if len(query) < 2:
		print("Query must be at least 2 characters.")
		return []
	normalizedQuery = normalize(query)
	queryBigram = bigrams(normalizedQuery)
	with open(Path(cfg.OUTPUT_DIR) / cfg.INDEX_FILE, "r", encoding="utf-8") as file:
		data = json.load(file)
	filtered = [data[chunk] for chunk in queryBigram if chunk in data]
	if not filtered:
		print("No results found.")
		return []
	candidatesFile = set(filtered[0]).intersection(*filtered[1:])
	validPages = {}
	for cand in candidatesFile:
		sameChunkList = []
		for i in range(len(filtered)):
			sameChunkList.append(filtered[i][cand])
		validPages[cand] =  set(sameChunkList[0]).intersection(*sameChunkList[1:])
	fileList = []
	with open(Path(cfg.OUTPUT_DIR) / cfg.INFO_FILE, "r", encoding="utf-8") as infoFile:
		fileList = infoFile.read().splitlines() # readlines() contains "\n"
	hitCount = 0
	result = []
	for fileId in sorted(validPages, key=int):
		for page in sorted(validPages[fileId]):
			hitCount += 1
			result.append({
				"page": page,
				"file": fileList[int(fileId)],
				"href": fileList[int(fileId)]
			})
			pageInfo = f"Page {page:<4} in " if page >= 0 else "File name of "
			if log: print(f" {hitCount:<5}: {pageInfo}{fileList[int(fileId)]}")
	return result
