import os

import matplotlib
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QHBoxLayout,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class GraphWindow(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graph Window")
        self.setObjectName("graphWindow")
        self.resize(900, 520)

        # dark style for the graph, to match the main window
        matplotlib.rcParams["figure.facecolor"] = "#0f172a"
        matplotlib.rcParams["axes.facecolor"] = "#131d36"
        matplotlib.rcParams["axes.edgecolor"] = "#475569"
        matplotlib.rcParams["axes.labelcolor"] = "#cbd5e1"
        matplotlib.rcParams["axes.titlecolor"] = "#e2e8f0"
        matplotlib.rcParams["xtick.color"] = "#94a3b8"
        matplotlib.rcParams["ytick.color"] = "#94a3b8"
        matplotlib.rcParams["text.color"] = "#e2e8f0"
        matplotlib.rcParams["grid.color"] = "#334155"
        matplotlib.rcParams["legend.facecolor"] = "#1e293b"
        matplotlib.rcParams["legend.edgecolor"] = "#334155"

        self.figure = Figure(layout="constrained")  # keeps the axis labels inside the window
        self.ax = self.figure.add_subplot(111)
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.canvas = FigureCanvas(self.figure)

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])

        self.draw_button = QPushButton("Draw")
        self.equilibrium_button = QPushButton("Final temperature")
        self.clear_button = QPushButton("Clear")
        self.export_button = QPushButton("Export to CSV")

        controls_panel = QFrame()
        controls_panel.setObjectName("graphControls")
        controls_layout = QVBoxLayout(controls_panel)
        controls_layout.setContentsMargins(20, 20, 20, 20)
        controls_layout.setSpacing(12)
        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.draw_button)
        controls_layout.addWidget(self.equilibrium_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addWidget(self.export_button)
        controls_layout.addStretch()

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(18, 18, 18, 18)
        main_layout.setSpacing(18)
        main_layout.addWidget(self.canvas, stretch=1)
        main_layout.addWidget(controls_panel)

        self.draw_button.clicked.connect(self.draw_button_method)
        self.equilibrium_button.clicked.connect(self.equilibrium_button_method)
        self.clear_button.clicked.connect(self.clear_button_method)
        self.export_button.clicked.connect(self.export_button_method)

        with open("style.qss", "r", encoding="utf-8") as f:
            self.setStyleSheet(f.read())

    def draw_button_method(self):
        times = self.main_window.time_history
        if self.body_combo.currentText() == "Body 1":
            self.ax.plot(times, self.main_window.body1_temp_history, color='red', label='Body 1')
        else:
            self.ax.plot(times, self.main_window.body2_temp_history, color='blue', label='Body 2')
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.ax.legend()
        self.canvas.draw()

    def equilibrium_button_method(self):
        if len(self.main_window.time_history) == 0:
            return

        body1 = self.main_window.body1
        body2 = self.main_window.body2

        heat_1 = body1.mass * body1.heat_capacity
        heat_2 = body2.mass * body2.heat_capacity
        final_temp = (heat_1 * body1.temperature + heat_2 *  body2.temperature) / (heat_1 + heat_2)

        self.ax.axhline(final_temp, color='#facc15', linestyle='--',
                        label=f'Final: {final_temp:.1f}°C')
        self.ax.legend()
        self.canvas.draw()

    def clear_button_method(self):
        self.ax.clear()
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.canvas.draw()

    def export_button_method(self):
        times = self.main_window.time_history
        temps1 = self.main_window.body1_temp_history
        temps2 = self.main_window.body2_temp_history

        with open("results.csv", "w") as f:
            f.write("Time (s),Temperature 1 (°C),Temperature 2 (°C)\n")
            for i in range(len(times)):
                f.write(f"{times[i]},{temps1[i]},{temps2[i]}\n")

        os.startfile("results.csv")
