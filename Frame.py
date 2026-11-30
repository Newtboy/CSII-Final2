import os.path

import PyQt6.QtWidgets
from PyQt6.QtWidgets import *

import Shortcut
from TextGen import TextGen
from windows import Ui_queryWindow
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

			f = open("saved" + os.sep + "generated.txt", "w", encoding="utf-8")
			f.write(self.ai.lastGenned)
			f.close()


class QueryFrame(QDialog, Ui_queryWindow): # {
	def __init__(self):
		super().__init__()
		self.setupUi(self)
		self.num = 0

		self.buttonCancel.clicked.connect(self.cancel)
		self.buttonSubmit.clicked.connect(self.submit)

	def cancel(self):
		self.reject()

	def submit(self):
		if (not self.wordCountInput.text().isnumeric()): # {
			print("Bruh")
		else:
			self.num = int(self.wordCountInput.text())-1
			self.accept()