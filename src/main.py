import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow

print("CONNECTED TO SROXAI DATABASE://")
print("SCBS INITIALIZED")

app = QApplication(sys.argv)

window = MainWindow()

window.show()

app.exec(   )
