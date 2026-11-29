import os
from random import *
import re

class TextGen(): # {
	def __init__(self):
		self.merged: dict[str,list[str]] = {}


	def genText(self, numWords) -> str:
		if (self.merged == {}): # {
			return "[Error: No data loaded]";
		# }
		keys = list(self.merged.keys())
		curr = keys[randint(0, len(keys)-1)]
		output = curr + " "
		for i in range(numWords): # {
			index = i+1

			try: # {
				result = self.merged[curr]
			# }
			except KeyError: # {
				break;
			# }
			if (result is None or len(result) == 0): # {
				break;
			wordIndex = randint(0, len(result)-1)
			curr = result[wordIndex];
			output += curr + " "
			if (index % 20 == 0): # {
				output += "\n"
			# }
		# }
		return output
	# }

	def loadFiles(self) -> None:
		filenames = {
			"asv", "bishops", "coverdale", "geneva",
			"kjv", "net", "niv", "tyndale", "web",
			"bmb", "lotf", "lotrtfotr", "macbeth",
			"swtpm", "hpss", "hpcos", "hppoa",
			"hpgof", "hplc", "md", "wap",
			"ut", "dc"
		};
		for name in filenames: # {
			print(f"Loading {name}")
			partial = self.__readFile(name)
			self.__mergeMaps(partial)
		print("\nAll files loaded.\n\n---------------------------------------------------------------------\n")

	def __readFile(self, name) -> dict[str, list[str]]:
		with open("textFiles" + os.sep + name + ".txt", "r", encoding="utf-8") as f: # {
			data: dict[str,list[str]] = {}
			wordList = f.read().split()
			if (len(wordList) == 0): # {
				return data;
			curr = self.__cleanWord(wordList[0])
			for i, word in enumerate(wordList): # {
				if (i == len(wordList)-1): # {
					break;
				next = self.__cleanWord(wordList[i+1]);
				if (curr not in data.keys()): # {
					data.update({curr:[]})
				if (next == ""): # {
					continue;
				data[curr].append(next)
				curr = next;
			# }
			return data;
		# }
	# }

	def __cleanWord(self, word) -> str:
		wordl = word.strip()
		if (wordl == ""): # {
			return "";
		# }
		core = re.sub("(?<!\\d):|:(?!\\d)|[^a-zA-Z0-9:']", "", wordl)
		punctuation = re.sub("[a-zA-Z0-9:']", "", wordl)
		return core.lower() + punctuation;

	def __mergeMaps(self, map) -> None:
		if (len(map) == 0): # {
			return;
		for key in map.keys(): # {
			sourceList = map.get(key)
			self.merged.setdefault(key, []).extend(sourceList)