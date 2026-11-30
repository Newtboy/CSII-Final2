# This file was AI generated
import os
import sys
import subprocess
from pathlib import Path


def createDesktopShortcut(folderPath: str) -> None:
	"""Creates a desktop shortcut to the specified folder."""

	folder = Path(folderPath).resolve()
	desktop = Path.home() / "Desktop"

	shortcutName = "Oopsie >:)"

	if sys.platform == "win32": # {
		import winshell

		shortcutPath = getAvailablePath(desktop, shortcutName, ".lnk")

		with winshell.shortcut(str(shortcutPath)) as shortcut:
			shortcut.path = str(folder)
			shortcut.description = "Shortcut to program output folder"

	elif sys.platform == "darwin": # {
		shortcutPath = getAvailablePath(desktop, shortcutName)
		shortcutPath.symlink_to(folder, target_is_directory=True)

	else:
		raise OSError("Unsupported operating system")

def getAvailablePath(desktop: Path, name: str, extension: str = "") -> Path:
	"""Finds an unused filename, appending (n) if necessary."""

	shortcutPath = desktop / f"{name}{extension}"

	n = 1
	while shortcutPath.exists() or shortcutPath.is_symlink(): # {
		shortcutPath = desktop / f"{name} ({n}){extension}"
		n += 1

	return shortcutPath