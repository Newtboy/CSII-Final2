import os
from random import *
import re
from path import Path

class TextGen(): # {
	def __init__(self):
		self.merged: dict[str,list[str]] = {}
		self.lastGenned = ""

	def genText(self, numWords) -> str:
		if (self.merged == {}): # {
			return "[Error: No data loaded]";
		# }
		if (numWords <= 1): # {
			return "Too few words to generate."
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
				curr = keys[randint(0, len(keys)-1)];
				result = self.merged[curr]
			# }
			while (result is None or len(result) == 0): # {
				curr = keys[randint(0, len(keys) - 1)];
				result = self.merged[curr];
			# }
			wordIndex = randint(0, len(result)-1)
			curr = result[wordIndex];
			output += curr + " "
			if (index % 20 == 0): # {
				output += "\n"
			# }
		# }
		self.lastGenned = output
		return output
	# }

	def loadFiles(self) -> None:
		folder = Path.cwd() + os.sep + "textFiles" + os.sep
		filenames = [f.name for f in folder.glob("*.txt") if f.is_file()]
		for name in filenames: # {
			partial = self.__readFile(name)
			self.__mergeMaps(partial)
		print("\nAll files loaded.\n\n---------------------------------------------------------------------\n")

	def __readFile(self, name) -> dict[str, list[str]]:
		path = "textFiles" + os.sep + name
		with open(path, "r", encoding="utf-8") as f: # {
			print(f"Loading {name} ({os.path.getsize(path)} bytes)")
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