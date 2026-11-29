import re

from About import AboutWindow
from GraphWindow import GraphWindow
from Body import Body
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QFormLayout,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)
        self.time = 0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.setObjectName("mainWindow")

        self.caption_label = QLabel(
            "Insulated system - no heat loss to the environment"
        )
        self.caption_label.setObjectName("systemCaption")
        self.caption_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.left_slider = QSlider(Qt.Orientation.Vertical)
        self.left_slider.setRange(0, 200)
        self.left_slider.setValue(200)

        self.left_body = QLabel()
        self.left_body.setObjectName("leftBody")
        self.left_body.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.left_body.setWordWrap(True)

        self.left_body_frame = QFrame()
        self.left_body_frame.setObjectName("leftBodyFrame")
        left_body_frame_layout = QVBoxLayout(self.left_body_frame)
        left_body_frame_layout.setContentsMargins(8, 8, 8, 8)
        left_body_frame_layout.addWidget(self.left_body)

        self.right_body = QLabel()
        self.right_body.setObjectName("rightBody")
        self.right_body.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.right_body.setWordWrap(True)

        self.right_body_frame = QFrame()
        self.right_body_frame.setObjectName("rightBodyFrame")
        right_body_frame_layout = QVBoxLayout(self.right_body_frame)
        right_body_frame_layout.setContentsMargins(8, 8, 8, 8)
        right_body_frame_layout.addWidget(self.right_body)

        self.right_slider = QSlider(Qt.Orientation.Vertical)
        self.right_slider.setRange(0, 200)
        self.right_slider.setValue(0)

        self.left_temp_label = QLabel("Temperature:")
        self.left_temp_box = QDoubleSpinBox()
        self.left_temp_box.setReadOnly(True)
        self.left_temp_box.setRange(0, 200)
        self.left_temp_box.setSuffix(" °C")

        self.left_mass_label = QLabel("Mass:")
        self.left_mass_box = QDoubleSpinBox()
        self.left_mass_box.setRange(0.01, 1000)
        self.left_mass_box.setValue(10)
        self.left_mass_box.setSuffix(" kg")

        self.left_capacity_label = QLabel("Heat capacity:")
        self.left_capacity_box = QDoubleSpinBox()
        self.left_capacity_box.setRange(0.01, 10000)
        self.left_capacity_box.setValue(0.4)
        self.left_capacity_box.setSuffix(" J/kg°C")

        self.right_temp_label = QLabel("Temperature:")
        self.right_temp_box = QDoubleSpinBox()
        self.right_temp_box.setReadOnly(True)
        self.right_temp_box.setSuffix(" °C")

        self.right_mass_label = QLabel("Mass:")
        self.right_mass_box = QDoubleSpinBox()
        self.right_temp_box.setRange(0, 200)
        self.right_mass_box.setRange(0.01, 1000)
        self.right_mass_box.setValue(10)
        self.right_mass_box.setSuffix(" kg")

        self.right_capacity_label = QLabel("Heat capacity:")
        self.right_capacity_box = QDoubleSpinBox()
        self.right_capacity_box.setRange(0.01, 10000)
        self.right_capacity_box.setValue(0.4)
        self.right_capacity_box.setSuffix(" J/kg°C")

        self.conductivity_label = QLabel("Conductivity:")
        self.conductivity_box = QDoubleSpinBox()
        self.conductivity_box.setRange(0.01, 100)
        self.conductivity_box.setValue(1)
        self.conductivity_box.setSuffix(" J/s°C")

        self.connector = QLabel()
        self.connector.setObjectName("connector")
        self.connector.setFixedHeight(16)

        self.start_stop_button = QPushButton("Start")
        self.start_stop_button.setCheckable(True)
        self.graphs_button = QPushButton("Graphs")
        self.about_button = QPushButton("About")

        left_body_layout = QHBoxLayout()
        left_body_layout.addWidget(
            self.left_slider, alignment=Qt.AlignmentFlag.AlignVCenter
        )
        left_body_layout.addWidget(self.left_body_frame)

        right_body_layout = QHBoxLayout()
        right_body_layout.addWidget(self.right_body_frame)
        right_body_layout.addWidget(
            self.right_slider, alignment=Qt.AlignmentFlag.AlignVCenter
        )

        left_form = QFormLayout()
        left_form.addRow(self.left_temp_label, self.left_temp_box)
        left_form.addRow(self.left_mass_label, self.left_mass_box)
        left_form.addRow(self.left_capacity_label, self.left_capacity_box)

        right_form = QFormLayout()
        right_form.addRow(self.right_temp_label, self.right_temp_box)
        right_form.addRow(self.right_mass_label, self.right_mass_box)
        right_form.addRow(self.right_capacity_label, self.right_capacity_box)

        left_layout = QVBoxLayout()
        left_layout.addLayout(left_body_layout)
        left_layout.addLayout(left_form)

        right_layout = QVBoxLayout()
        right_layout.addLayout(right_body_layout)
        right_layout.addLayout(right_form)

        self.middle_controls = QVBoxLayout()
        self.middle_controls.addWidget(self.conductivity_label)
        self.middle_controls.addWidget(self.conductivity_box)
        self.middle_controls.addStretch()
        self.middle_controls.addWidget(self.connector)
        self.middle_controls.addStretch()
        self.middle_controls.addWidget(self.start_stop_button)
        self.middle_controls.addWidget(self.graphs_button)
        self.middle_controls.addWidget(self.about_button)

        lab_layout = QHBoxLayout()
        lab_layout.addLayout(left_layout)
        lab_layout.addLayout(self.middle_controls)
        lab_layout.addLayout(right_layout)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.caption_label)
        main_layout.addLayout(lab_layout)
        self.setLayout(main_layout)

        self.left_slider.valueChanged.connect(self.left_temperature_changed)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)
        self.left_mass_box.valueChanged.connect(self.update_body_sizes)
        self.right_mass_box.valueChanged.connect(self.update_body_sizes)
        self.left_mass_box.valueChanged.connect(self.update_body_text)
        self.right_mass_box.valueChanged.connect(self.update_body_text)
        self.start_stop_button.toggled.connect(self.start_stop_button_method)
        self.graphs_button.clicked.connect(self.graphs_button_method)
        self.about_button.clicked.connect(self.about_button_method)

        with open("style.qss", "r", encoding="utf-8") as f:
            self.setStyleSheet(f.read())

        self.left_temperature_changed(self.left_slider.value())
        self.right_temperature_changed(self.right_slider.value())
        self.update_body_sizes()


    def left_temperature_changed(self, value):
        self.left_temp_box.setValue(value)
        red = int(value / 200 * 255)
        blue = 255 - red
        self.left_body.setStyleSheet(f"background-color: rgb({red}, 0, {blue});")
        self.update_connector()
        self.update_body_text()

    def right_temperature_changed(self, value):
        self.right_temp_box.setValue(value)
        red = int(value / 200 * 255)
        blue = 255 - red
        self.right_body.setStyleSheet(f"background-color: rgb({red}, 0, {blue});")
        self.update_connector()
        self.update_body_text()

    def update_body_text(self):
        self.left_body.setText(
            f"Body 1\n{self.left_temp_box.value():.1f}°C\n"
            f"{self.left_mass_box.value():g} kg"
        )
        self.right_body.setText(
            f"Body 2\n{self.right_temp_box.value():.1f}°C\n"
            f"{self.right_mass_box.value():g} kg"
        )

    def update_body_sizes(self):
        left_side = round(50 + 15 * self.left_mass_box.value() ** (1 / 3))
        right_side = round(50 + 15 * self.right_mass_box.value() ** (1 / 3))
        self.left_body.setFixedSize(left_side, left_side)
        self.right_body.setFixedSize(right_side, right_side)

    def update_connector(self):
        def background_color(body):
            body_stylesheet = body.styleSheet()
            if not body_stylesheet:
                body_stylesheet = re.search(
                    rf"#{re.escape(body.objectName())}\s*\{{([^}}]+)\}}",
                    self.styleSheet(),
                    re.DOTALL,
                ).group(1)
            return re.search(
                r"background-color:\s*([^;]+)", body_stylesheet
            ).group(1).strip()

        left_color = background_color(self.left_body)
        right_color = background_color(self.right_body)
        self.connector.setStyleSheet(
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:0, "
            f"stop:0 {left_color}, stop:1 {right_color});"
        )

    def start_stop_button_method(self, checked):
        if checked:
            self.time = 0
            self.time_history = []
            self.body1_temp_history = []
            self.body2_temp_history = []
            self.body1 = Body(self.left_mass_box.value(),
                              self.left_capacity_box.value(),
                              self.left_slider.value())
            self.body2 = Body(self.right_mass_box.value(),
                              self.right_capacity_box.value(),
                              self.right_slider.value())
            self.start_stop_button.setText("Stop")
            self.timer.start(10)
        else:
            self.timer.stop()
            self.start_stop_button.setText("Start")

    def graphs_button_method(self):
        self.graph_window.show()

    def about_button_method(self):
        self.about_window.show()

    def timer_method(self):
        dt = 0.01
        conductivity = self.conductivity_box.value()

        current1 = conductivity * (self.body2.temperature - self.body1.temperature)
        current2 = conductivity * (self.body1.temperature - self.body2.temperature)

        heat1 = current1 * dt
        heat2 = current2 * dt

        temp1 = self.body1.add_heat(heat1)
        temp2 = self.body2.add_heat(heat2)

        self.left_slider.setValue(int(temp1))
        self.right_slider.setValue(int(temp2))
        self.left_temp_box.setValue(temp1)
        self.right_temp_box.setValue(temp2)

        self.time = self.time + dt
        self.time_history.append(self.time)
        self.body1_temp_history.append(temp1)
        self.body2_temp_history.append(temp2)
        self.update_body_text()


if __name__ == "__main__":
    app = QApplication()
    window = HeatTransfer()
    window.show()
    app.exec()
