import random

from PySide6.QtCore import QRectF, Qt, QTimer
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QWidget


class Confetti(QWidget):
    """A transparent layer on top of the window that shows falling confetti."""

    COLORS = ["#f87171", "#fb923c", "#facc15", "#4ade80", "#60a5fa", "#a78bfa", "#f472b6"]

    def __init__(self, parent):
        super().__init__(parent)
        # clicks go through the confetti to the buttons below it
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.pieces = []
        self.frames_left = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.move_pieces)
        self.hide()

    def start(self):
        # cover the whole window
        self.setGeometry(self.parent().rect())
        self.raise_()
        self.pieces = []
        for i in range(160):
            piece = {
                "x": random.uniform(0, self.width()),
                "y": random.uniform(-self.height() * 0.6, 0),
                "speed_x": random.uniform(-1.5, 1.5),
                "speed_y": random.uniform(2, 5),
                "angle": random.uniform(0, 360),
                "spin": random.uniform(-10, 10),
                "size": random.uniform(6, 11),
                "color": QColor(random.choice(self.COLORS)),
            }
            self.pieces.append(piece)
        self.frames_left = 150  # about 2.5 seconds at 60 frames per second
        self.show()
        self.timer.start(16)

    def move_pieces(self):
        for piece in self.pieces:
            piece["x"] = piece["x"] + piece["speed_x"]
            piece["y"] = piece["y"] + piece["speed_y"]
            piece["speed_y"] = piece["speed_y"] + 0.05  # a little gravity
            piece["angle"] = piece["angle"] + piece["spin"]
        self.frames_left = self.frames_left - 1
        if self.frames_left <= 0:
            self.timer.stop()
            self.hide()
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        for piece in self.pieces:
            painter.save()
            painter.translate(piece["x"], piece["y"])
            painter.rotate(piece["angle"])
            painter.setBrush(piece["color"])
            size = piece["size"]
            painter.drawRect(QRectF(-size / 2, -size / 4, size, size / 2))
            painter.restore()
