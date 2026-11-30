from Frame import *

def main() -> None: # {
	app = QApplication([])
	window = Frame()
	window.show()
	app.exec()
# }

if (__name__ == "__main__"): # {
	main()