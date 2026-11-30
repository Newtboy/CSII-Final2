from PyQt6.QtWidgets import QDialog
from windows import Ui_queryWindow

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