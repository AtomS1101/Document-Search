import jaconv


def normalize(text: str) -> str:
	normalized = text.replace("\n", "")
	normalized = "".join(normalized.split())
	normalized = jaconv.normalize(normalized, "NFKC")
	if normalized.replace(" ", "") == "": return "" # Early return
	normalized = jaconv.kata2hira(normalized)
	normalized = normalized.lower().strip()
	return normalized

def bigrams(text: str) -> set[str]:
	if len(text) == 1: return {text}
	return {text[i:i + 2] for i in range(len(text) - 1)}

if __name__ == "__main__":
	text = "This is a test sentence. 半角スペース' '、全角スペース'　'、タブ'	'\nアイウエオ、ｱｲｳｴｵ、１２３、123、ABC、abc、ａｂｃＡＢＣ"
	print(text)
	print("---")
	print(normalize(text))
