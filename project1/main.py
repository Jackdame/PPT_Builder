from create import init
from demand import MainWindow
from api_calls import call
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import *
import sys


def main():
    app = QApplication(sys.argv)
    app.setFont(QFont("Arial", 10))
    window = MainWindow(api_callback=init)
    window.show()
    sys.exit(app.exec_())
    


if __name__ == '__main__':
    main()