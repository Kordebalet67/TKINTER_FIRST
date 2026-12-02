import sys
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow, QTabBar

app = QApplication(sys.argv)

main_window = QMainWindow()
tab_bar = QTabBar(main_window)

tab_bar.addTab("sads")
tab_bar.addTab("sads")
tab_bar.addTab("sads")
tab_bar.addTab("sads")
tab_bar.addTab("sads")

main_window.showFullScreen()


sys.exit(app.exec())