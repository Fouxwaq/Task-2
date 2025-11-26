import io
import sys

from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtCore import QPoint
from random import randint

from PyQt6 import uic

class MyApplication(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI.ui", self)
        self.pushButton.clicked.connect(self.run)
        self.a = False
        self.circles = []

    def paintEvent(self, event):
        qp = QPainter(self)
        qp.begin(self)
        if self.a:
            self.d_g(qp)
            self.a = False
        for center, radius in self.circles:
            qp.setBrush(QColor(255, 255, 0))
            qp.drawEllipse(center, radius, radius)
        qp.end()

    def d_g(self, qp):
        x = randint(1, 100)
        self.circles.append((QPoint(randint(20, 700), randint(20, 700)), x))
        self.update()

    def run(self):
        self.a = True
        self.update()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = MyApplication()
    ex.show()
    sys.exit(app.exec())