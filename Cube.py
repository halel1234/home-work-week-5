from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPolygonF
from PySide6.QtWidgets import QWidget


class Cube(QWidget):
    """A widget that draws a 3D-looking cube: a front face, a top face and a side face."""

    def __init__(self):
        super().__init__()
        self.color = QColor(255, 0, 0)
        self.text = ""
        self.side = 80

    def set_color(self, red, green, blue):
        self.color = QColor(red, green, blue)
        self.update()  # ask Qt to repaint the cube

    def setText(self, text):
        self.text = text
        self.update()

    def set_side(self, side):
        # the widget is a bit bigger than the front face, to make room for the 3D faces
        self.side = side
        depth = self.depth()
        self.setFixedSize(side + depth, side + 2 * depth)

    def depth(self):
        return int(self.side * 0.22)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(QColor(255, 255, 255, 60))

        side = self.side
        depth = self.depth()
        top = depth  # the front face starts below the top face

        # top face (lighter)
        top_face = QPolygonF([
            QPointF(0, top), QPointF(depth, 0),
            QPointF(side + depth, 0), QPointF(side, top),
        ])
        painter.setBrush(self.color.lighter(140))
        painter.drawPolygon(top_face)

        # side face (darker)
        side_face = QPolygonF([
            QPointF(side, top), QPointF(side + depth, 0),
            QPointF(side + depth, side), QPointF(side, top + side),
        ])
        painter.setBrush(self.color.darker(160))
        painter.drawPolygon(side_face)

        # front face
        front = QRectF(0, top, side, side)
        painter.setBrush(self.color)
        painter.drawRect(front)

        # text on the front face
        painter.setPen(QColor(255, 255, 255))
        font = QFont("Segoe UI")
        font.setBold(True)
        font.setPixelSize(max(11, int(side / 6.5)))
        painter.setFont(font)
        painter.drawText(front, Qt.AlignmentFlag.AlignCenter, self.text)
