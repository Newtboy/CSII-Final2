from Frame import *
from TextGen import *

def main() -> None: # {
	frame = Frame()
	ai = TextGen()
	ai.loadFiles()
	print(ai.genText(300))
# }

if (__name__ == "__main__"): # {
	main()