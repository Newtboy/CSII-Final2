import os.path

import path
from PyQt6.QtWidgets import *

from QueryFrame import QueryFrame
from TextGen import TextGen
from mainWindow import Ui_StudentGPT

class Frame(QMainWindow, Ui_StudentGPT): # {
	"""main gui with logic, viewed by user"""

	def __init__(self) -> None:
		"""Initialize the interface, media player, and button connections"""
		super().__init__()
		self.setupUi(self)
		self.subMenu = QueryFrame()
		self.ai = TextGen()
		self.ai.loadFiles()

		self.generateMenuButton.triggered.connect(self.menuCreateF) # APPARENTLY it's DIFFERENT for menu buttons
		self.saveMenuButton.triggered.connect(self.saveText)

	def menuCreateF(self):
		"""
		Show the submenu that asks for how many words you want to generate
		:return:
		"""

		if (self.subMenu.exec() == QDialog.DialogCode.Accepted): # {
			self.textLabel.setText(self.ai.genText(self.subMenu.num))
		else:
			pass
	# }

	def saveText(self):
		if (self.ai.lastGenned == ""): # {
			QMessageBox.warning(self, "Whoopsies", "Generate text to save.")
		else:
			os.makedirs("saved", exist_ok=True)
			fName = "generated.txt"
			fPath = path.Path("saved" + os.sep + fName)
			i=0
			while (fPath.is_file()): # {
				i += 1
				fName = f"generated({i}).txt"
				fPath = path.Path("saved"+os.sep+fName)

			f = open("saved" + os.sep + fName, "w", encoding="utf-8")
			f.write(self.ai.lastGenned)
			f.close()