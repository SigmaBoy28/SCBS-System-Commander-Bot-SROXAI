from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout
)
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SCBS")
        self.resize(1200, 720)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()

        central.setLayout(layout)

        title = QLabel("CONNECTED TO SROXAI HQ://")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("SYSTEM COMMANDER BOT")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        status = QLabel("STATUS: ONLINE")
        status.setAlignment(Qt.AlignmentFlag.AlignCenter)

        button = QPushButton("INITIALIZE")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(status)
        layout.addWidget(button)
