from About import AboutWindow
from GraphWindow import GraphWindow
from Body import Body
from Cube import Cube
from Confetti import Confetti
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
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
        self.left_color = "rgb(255, 0, 0)"
        self.right_color = "rgb(0, 0, 255)"
        self.materials = {
            "Water": 4186,
            "Ice": 2100,
            "Wood": 1700,
            "Aluminum": 897,
            "Glass": 840,
            "Steel": 490,
            "Copper": 385,
            "Gold": 129,
        }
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
        self.left_slider.setMinimumHeight(180)

        self.left_body = Cube()

        self.right_body = Cube()

        self.right_slider = QSlider(Qt.Orientation.Vertical)
        self.right_slider.setRange(0, 200)
        self.right_slider.setValue(0)
        self.right_slider.setMinimumHeight(180)

        self.left_temp_label = QLabel("Temperature:")
        self.left_temp_box = QDoubleSpinBox()
        self.left_temp_box.setReadOnly(True)
        self.left_temp_box.setObjectName("tempBox")
        self.left_temp_box.setRange(0, 5000)  # can go above 200 with a heater
        self.left_temp_box.setSuffix(" °C")

        self.left_mass_label = QLabel("Mass:")
        self.left_mass_box = QDoubleSpinBox()
        self.left_mass_box.setRange(0.01, 1000)
        self.left_mass_box.setValue(10)
        self.left_mass_box.setSuffix(" kg")

        self.left_material_label = QLabel("Material:")
        self.left_material_combo = QComboBox()
        self.left_material_combo.addItems(["Custom", "Water", "Ice", "Wood", "Aluminum", "Glass", "Steel", "Copper", "Gold"])

        self.left_capacity_label = QLabel("Heat capacity:")
        self.left_capacity_box = QDoubleSpinBox()
        self.left_capacity_box.setRange(0.01, 10000)
        self.left_capacity_box.setValue(0.4)
        self.left_capacity_box.setSuffix(" J/kg°C")

        self.left_heater_label = QLabel("Heater:")
        self.left_heater_box = QDoubleSpinBox()
        self.left_heater_box.setRange(0, 10000)
        self.left_heater_box.setValue(0)
        self.left_heater_box.setSingleStep(10)
        self.left_heater_box.setSuffix(" W")

        self.right_temp_label = QLabel("Temperature:")
        self.right_temp_box = QDoubleSpinBox()
        self.right_temp_box.setReadOnly(True)
        self.right_temp_box.setObjectName("tempBox")
        self.right_temp_box.setSuffix(" °C")

        self.right_mass_label = QLabel("Mass:")
        self.right_mass_box = QDoubleSpinBox()
        self.right_temp_box.setRange(0, 5000)  # can go above 200 with a heater
        self.right_mass_box.setRange(0.01, 1000)
        self.right_mass_box.setValue(10)
        self.right_mass_box.setSuffix(" kg")

        self.right_material_label = QLabel("Material:")
        self.right_material_combo = QComboBox()
        self.right_material_combo.addItems(["Custom", "Water", "Ice", "Wood", "Aluminum", "Glass", "Steel", "Copper", "Gold"])

        self.right_capacity_label = QLabel("Heat capacity:")
        self.right_capacity_box = QDoubleSpinBox()
        self.right_capacity_box.setRange(0.01, 10000)
        self.right_capacity_box.setValue(0.4)
        self.right_capacity_box.setSuffix(" J/kg°C")

        self.right_heater_label = QLabel("Heater:")
        self.right_heater_box = QDoubleSpinBox()
        self.right_heater_box.setRange(0, 10000)
        self.right_heater_box.setValue(0)
        self.right_heater_box.setSingleStep(10)
        self.right_heater_box.setSuffix(" W")

        self.conductivity_label = QLabel("Conductivity:")
        self.conductivity_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.conductivity_box = QDoubleSpinBox()
        self.conductivity_box.setRange(0.01, 100)
        self.conductivity_box.setValue(1)
        self.conductivity_box.setSuffix(" J/s°C")

        self.speed_label = QLabel("Speed:")
        self.speed_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.speed_combo = QComboBox()
        self.speed_combo.addItems(["x1", "x10", "x100", "x1000"])

        self.connector = QLabel()
        self.connector.setObjectName("connector")
        self.connector.setFixedHeight(22)
        self.connector.setMinimumWidth(120)

        self.start_stop_button = QPushButton("Start")
        self.start_stop_button.setCheckable(True)
        self.graphs_button = QPushButton("Graphs")
        self.about_button = QPushButton("About")

        # --- the "lab": slider, cube, rod, cube, slider - all in one row ---
        self.lab_frame = QFrame()
        self.lab_frame.setObjectName("labFrame")
        lab_row = QHBoxLayout(self.lab_frame)
        lab_row.setContentsMargins(16, 16, 16, 16)
        lab_row.setSpacing(0)
        lab_row.addWidget(self.left_slider, alignment=Qt.AlignmentFlag.AlignVCenter)
        lab_row.addSpacing(16)
        lab_row.addWidget(self.left_body, alignment=Qt.AlignmentFlag.AlignVCenter)
        lab_row.addWidget(self.connector, 1, alignment=Qt.AlignmentFlag.AlignVCenter)
        lab_row.addWidget(self.right_body, alignment=Qt.AlignmentFlag.AlignVCenter)
        lab_row.addSpacing(16)
        lab_row.addWidget(self.right_slider, alignment=Qt.AlignmentFlag.AlignVCenter)
        self.lab_frame.setMinimumHeight(300)

        # --- controls under the lab: left body | middle | right body ---
        left_form = QFormLayout()
        left_form.addRow(self.left_temp_label, self.left_temp_box)
        left_form.addRow(self.left_mass_label, self.left_mass_box)
        left_form.addRow(self.left_material_label, self.left_material_combo)
        left_form.addRow(self.left_capacity_label, self.left_capacity_box)
        left_form.addRow(self.left_heater_label, self.left_heater_box)

        right_form = QFormLayout()
        right_form.addRow(self.right_temp_label, self.right_temp_box)
        right_form.addRow(self.right_mass_label, self.right_mass_box)
        right_form.addRow(self.right_material_label, self.right_material_combo)
        right_form.addRow(self.right_capacity_label, self.right_capacity_box)
        right_form.addRow(self.right_heater_label, self.right_heater_box)

        left_card = QFrame()
        left_card.setObjectName("controlCard")
        left_card.setLayout(left_form)

        right_card = QFrame()
        right_card.setObjectName("controlCard")
        right_card.setLayout(right_form)

        self.middle_controls = QVBoxLayout()
        self.middle_controls.addWidget(self.conductivity_label)
        self.middle_controls.addWidget(self.conductivity_box)
        self.middle_controls.addWidget(self.speed_label)
        self.middle_controls.addWidget(self.speed_combo)
        self.middle_controls.addSpacing(6)
        self.middle_controls.addWidget(self.start_stop_button)
        self.middle_controls.addWidget(self.graphs_button)
        self.middle_controls.addWidget(self.about_button)
        self.middle_controls.addStretch()

        controls_row = QHBoxLayout()
        controls_row.setSpacing(14)
        controls_row.addWidget(left_card, 1)
        controls_row.addLayout(self.middle_controls)
        controls_row.addWidget(right_card, 1)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(18, 14, 18, 18)
        main_layout.setSpacing(10)
        main_layout.addWidget(self.caption_label)
        main_layout.addWidget(self.lab_frame)
        main_layout.addLayout(controls_row)
        self.setLayout(main_layout)

        self.left_slider.valueChanged.connect(self.left_temperature_changed)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)
        self.left_material_combo.currentTextChanged.connect(self.left_material_changed)
        self.right_material_combo.currentTextChanged.connect(self.right_material_changed)
        self.left_heater_box.valueChanged.connect(self.update_body_text)
        self.right_heater_box.valueChanged.connect(self.update_body_text)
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

        self.confetti = Confetti(self)  # confetti layer, shown when the temperatures meet


    def left_temperature_changed(self, value):
        self.left_temp_box.setValue(value)
        red = int(value / 200 * 255)
        blue = 255 - red
        self.left_color = f"rgb({red}, 0, {blue})"
        self.left_body.set_color(red, 0, blue)
        self.update_connector()
        self.update_body_text()

    def right_temperature_changed(self, value):
        self.right_temp_box.setValue(value)
        red = int(value / 200 * 255)
        blue = 255 - red
        self.right_color = f"rgb({red}, 0, {blue})"
        self.right_body.set_color(red, 0, blue)
        self.update_connector()
        self.update_body_text()

    def update_body_text(self):
        left_text = (f"Body 1\n{self.left_temp_box.value():.1f}°C\n"
                     f"{self.left_mass_box.value():g} kg")
        if self.left_heater_box.value() > 0:
            left_text = left_text + f"\n🔥 {self.left_heater_box.value():g} W"
        self.left_body.setText(left_text)

        right_text = (f"Body 2\n{self.right_temp_box.value():.1f}°C\n"
                      f"{self.right_mass_box.value():g} kg")
        if self.right_heater_box.value() > 0:
            right_text = right_text + f"\n🔥 {self.right_heater_box.value():g} W"
        self.right_body.setText(right_text)

    def update_body_sizes(self):
        left_side = round(50 + 15 * self.left_mass_box.value() ** (1 / 3))
        right_side = round(50 + 15 * self.right_mass_box.value() ** (1 / 3))
        self.left_body.set_side(left_side)
        self.right_body.set_side(right_side)

    def update_connector(self):
        # the rod goes smoothly from the left body's color to the right body's color
        self.connector.setStyleSheet(
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:0, "
            f"stop:0 {self.left_color}, stop:1 {self.right_color});"
        )

    def left_material_changed(self, material):
        if material != "Custom":
            self.left_capacity_box.setValue(self.materials[material])

    def right_material_changed(self, material):
        if material != "Custom":
            self.right_capacity_box.setValue(self.materials[material])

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
        speed = int(self.speed_combo.currentText()[1:])
        power1 = self.left_heater_box.value()
        power2 = self.right_heater_box.value()

        for i in range(speed):
            current1 = conductivity * (self.body2.temperature - self.body1.temperature)
            current2 = conductivity * (self.body1.temperature - self.body2.temperature)

            heat1 = (current1 + power1) * dt
            heat2 = (current2 + power2) * dt

            temp1 = self.body1.add_heat(heat1)
            temp2 = self.body2.add_heat(heat2)
            self.time = self.time + dt

        self.left_slider.setValue(int(temp1))
        self.right_slider.setValue(int(temp2))
        self.left_temp_box.setValue(temp1)
        self.right_temp_box.setValue(temp2)

        self.time_history.append(self.time)
        self.body1_temp_history.append(temp1)
        self.body2_temp_history.append(temp2)
        self.update_body_text()

        if abs(temp1 - temp2) < 0.1 and power1 == 0 and power2 == 0:
            self.start_stop_button.setChecked(False)
            self.confetti.start()


if __name__ == "__main__":
    app = QApplication()
    window = HeatTransfer()
    window.show()
    app.exec()
