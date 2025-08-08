import os
import json
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QSpinBox, QCheckBox, QSystemTrayIcon, QMenu, QDial, QSlider, QLineEdit
)
from PyQt6.QtGui import QIcon, QAction
from PyQt6.QtCore import QTimer, Qt, QUrl
from PyQt6.QtMultimedia import QSoundEffect

# ====== Styles ======
LIGHT_STYLE = """
QWidget { 
    background-color: #f0f5ff; 
    color: #202940; 
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 14px;
}
QPushButton { 
    background-color: #4e80ff; 
    color: white;
    border: none;
    border-radius: 8px; 
    padding: 8px 12px; 
    font-weight: bold;
    min-height: 30px;
}
QPushButton:hover { 
    background-color: #5e90ff; 
}
QPushButton:pressed { 
    background-color: #3e70ef; 
}
QLabel { 
    font-size: 15px;
    padding: 5px;
}
QSpinBox {
    border: 2px solid #d0d8f0;
    border-radius: 8px;
    padding: 0 8px;
    background: #ffffff;
    min-height: 35px;
    font-size: 16px;
    font-weight: bold;
}

/* Up/down buttons container */
QSpinBox::up-button, QSpinBox::down-button {
    subcontrol-origin: border;
    subcontrol-position: right;
    width: 20px;
    background-color: #e0e6ff;
    border: 1px solid #d0d8f0;
}

QSpinBox::up-button:hover, QSpinBox::down-button:hover {
    background-color: #4e80ff;
}

/* Up arrow */
QSpinBox::up-arrow {
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-bottom: 8px solid #666;
    width: 0px;
    height: 0px;
}

QSpinBox::up-arrow:hover {
    border-bottom-color: white;
}

/* Down arrow */
QSpinBox::down-arrow {
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 8px solid #666;
    width: 0px;
    height: 0px;
}

QSpinBox::down-arrow:hover {
    border-top-color: white;
}

QDial {
    background-color: #ffffff;
    border: 3px solid #d0d8f0;
    border-radius: 50px;
    min-width: 80px;
    min-height: 80px;
    max-width: 80px;
    max-height: 80px;
}

QDial::handle {
    background-color: #4e80ff;
    border: 2px solid #ffffff;
    border-radius: 6px;
    width: 12px;
    height: 12px;
}

QSlider::vertical {
    min-width: 20px;
    max-width: 20px;
    min-height: 100px;
    background: transparent;
}

QSlider::handle:vertical {
    background-color: #4e80ff;
    border: 2px solid #ffffff;
    width: 18px;
    height: 18px;
    border-radius: 9px;
    margin: 0 -2px;
}

QSlider::groove:vertical {
    background: #d0d8f0;
    width: 8px;
    border-radius: 4px;
}

QSlider::sub-page:vertical {
    background: #4e80ff;
    border-radius: 4px;
}

QLineEdit {
    border: 2px solid #d0d8f0;
    border-radius: 6px;
    padding: 6px;
    background: #ffffff;
    font-size: 14px;
    font-weight: bold;
    text-align: center;
}

QLineEdit:focus {
    border-color: #4e80ff;
}

QCheckBox { 
    spacing: 10px;
    font-size: 14px;
    min-height: 30px;
}
QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 4px;
    border: 2px solid #4e80ff;
}
QCheckBox::indicator:checked {
    background-color: #4e80ff;
}
"""

DARK_STYLE = """
QWidget { 
    background-color: #1a1e2e; 
    color: #e0e6ff; 
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 14px;
}
QPushButton { 
    background-color: #5065ca; 
    color: white;
    border: none;
    border-radius: 8px; 
    padding: 8px 12px; 
    font-weight: bold;
    min-height: 30px;
}
QPushButton:hover { 
    background-color: #6075da; 
}
QPushButton:pressed { 
    background-color: #4055ba; 
}
QLabel { 
    font-size: 15px;
    padding: 5px;
}
QSpinBox {
    border: 2px solid #323855;
    border-radius: 8px;
    padding: 0 8px;
    background: #252a40;
    color: #e0e6ff;
    min-height: 35px;
    font-size: 16px;
    font-weight: bold;
}

/* Up/down buttons container */
QSpinBox::up-button, QSpinBox::down-button {
    subcontrol-origin: border;
    subcontrol-position: right;
    width: 20px;
    background-color: #323855;
    border: 1px solid #454d68;
}

QSpinBox::up-button:hover, QSpinBox::down-button:hover {
    background-color: #5065ca;
}

/* Up arrow */
QSpinBox::up-arrow {
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-bottom: 8px solid #e0e6ff;
    width: 0px;
    height: 0px;
}

QSpinBox::up-arrow:hover {
    border-bottom-color: white;
}

/* Down arrow */
QSpinBox::down-arrow {
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 8px solid #e0e6ff;
    width: 0px;
    height: 0px;
}

QSpinBox::down-arrow:hover {
    border-top-color: white;
}

QDial {
    background-color: #252a40;
    border: 3px solid #323855;
    border-radius: 50px;
    min-width: 80px;
    min-height: 80px;
    max-width: 80px;
    max-height: 80px;
}

QDial::handle {
    background-color: #5065ca;
    border: 2px solid #e0e6ff;
    border-radius: 6px;
    width: 12px;
    height: 12px;
}

QSlider::vertical {
    min-width: 20px;
    max-width: 20px;
    min-height: 100px;
    background: transparent;
}

QSlider::handle:vertical {
    background-color: #5065ca;
    border: 2px solid #e0e6ff;
    width: 18px;
    height: 18px;
    border-radius: 9px;
    margin: 0 -2px;
}

QSlider::groove:vertical {
    background: #323855;
    width: 8px;
    border-radius: 4px;
}

QSlider::sub-page:vertical {
    background: #5065ca;
    border-radius: 4px;
}

QLineEdit {
    border: 2px solid #323855;
    border-radius: 6px;
    padding: 6px;
    background: #252a40;
    color: #e0e6ff;
    font-size: 14px;
    font-weight: bold;
    text-align: center;
}

QLineEdit:focus {
    border-color: #5065ca;
}

QCheckBox { 
    spacing: 10px;
    font-size: 14px;
    min-height: 30px;
}
QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 4px;
    border: 2px solid #5065ca;
}
QCheckBox::indicator:checked {
    background-color: #5065ca;
}
"""

class FocusApp(QWidget):
    def __init__(self, config):
        super().__init__()
        self.setWindowTitle("ConcenCy")
        self.setWindowIcon(QIcon("icon.png"))
        self.resize(550, 350) 

        # load config
        self.config = config
        self.theme = config.get("theme", "light")
        
        # Timer state
        self.timer = QTimer()
        self.timer.setInterval(1000)  # 1000ms = 1 second
        self.timer.timeout.connect(self.update_timer)
        self.remaining_time = 0
        self.is_work = True
        
        # Session tracking
        self.work_sessions_completed = 0
        self.break_sessions_completed = 0
        self.total_work_time = 0  # in seconds
        self.total_break_time = 0  # in seconds
        
        # Sound effects
        self.work_sound = QSoundEffect()
        self.break_sound = QSoundEffect()
        
        # Try to load sound files, but don't crash if they don't exist
        if os.path.exists("sounds/work_end.wav"):
            self.work_sound.setSource(QUrl.fromLocalFile(os.path.abspath("sounds/work_end.wav")))
        elif os.path.exists("work_end.wav"):
            self.work_sound.setSource(QUrl.fromLocalFile(os.path.abspath("work_end.wav")))
            
        if os.path.exists("sounds/break_end.wav"):
            self.break_sound.setSource(QUrl.fromLocalFile(os.path.abspath("sounds/break_end.wav")))
        elif os.path.exists("break_end.wav"):
            self.break_sound.setSource(QUrl.fromLocalFile(os.path.abspath("break_end.wav")))
        
        self.setup_ui()
        self.apply_theme(self.theme)

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)

        # Main timer display section
        timer_section = QVBoxLayout()
        timer_section.setSpacing(10)
        
        self.label = QLabel("READY TO FOCUS", alignment=Qt.AlignmentFlag.AlignCenter)
        self.label.setStyleSheet("font-size: 20px; font-weight: bold; color: #5065ca; letter-spacing: 2px;")
        
        self.time_label = QLabel("25:00", alignment=Qt.AlignmentFlag.AlignCenter)
        self.time_label.setStyleSheet("font-size: 90px; font-weight: 300; margin: 20px 0; letter-spacing: 3px;")
        
        timer_section.addWidget(self.label)
        timer_section.addWidget(self.time_label)

        # Settings in a clean horizontal layout
        settings_section = QVBoxLayout()
        settings_section.setSpacing(15)
        
        # Duration settings in a horizontal layout
        duration_layout = QHBoxLayout()
        duration_layout.setSpacing(20)
        
        # Work duration
        work_container = QVBoxLayout()
        work_label = QLabel("Focus")
        work_label.setStyleSheet("font-size: 14px; font-weight: bold; margin-bottom: 5px;")
        work_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Vertical slider
        self.work_slider = QSlider(Qt.Orientation.Vertical)
        self.work_slider.setMinimum(1)
        self.work_slider.setMaximum(120)
        self.work_slider.setValue(self.config.get("work_duration", 25))
        self.work_slider.setTickPosition(QSlider.TickPosition.TicksLeft)
        self.work_slider.setTickInterval(10)
        
        # Manual input field
        self.work_input = QLineEdit()
        self.work_input.setText(str(self.config.get("work_duration", 25)))
        self.work_input.setMaximumWidth(60)
        self.work_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.work_value_label = QLabel("min")
        self.work_value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.work_value_label.setStyleSheet("font-size: 12px; color: #666;")
        
        # Connect signals
        self.work_slider.valueChanged.connect(self.on_work_slider_changed)
        self.work_input.textChanged.connect(self.on_work_input_changed)
        self.work_slider.valueChanged.connect(self.update_display_time)
        
        # Layout for input and label - centered
        input_layout = QVBoxLayout()
        input_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        input_layout.addWidget(self.work_input)
        input_layout.addWidget(self.work_value_label)
        
        work_container.addWidget(work_label)
        work_container.addWidget(self.work_slider, alignment=Qt.AlignmentFlag.AlignCenter)
        work_container.addLayout(input_layout)
        
        # Break duration
        break_container = QVBoxLayout()
        break_label = QLabel("Break")
        break_label.setStyleSheet("font-size: 14px; font-weight: bold; margin-bottom: 5px;")
        break_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Vertical slider
        self.break_slider = QSlider(Qt.Orientation.Vertical)
        self.break_slider.setMinimum(1)
        self.break_slider.setMaximum(60)
        self.break_slider.setValue(self.config.get("break_duration", 5))
        self.break_slider.setTickPosition(QSlider.TickPosition.TicksLeft)
        self.break_slider.setTickInterval(5)
        
        # Manual input field
        self.break_input = QLineEdit()
        self.break_input.setText(str(self.config.get("break_duration", 5)))
        self.break_input.setMaximumWidth(60)
        self.break_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.break_value_label = QLabel("min")
        self.break_value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.break_value_label.setStyleSheet("font-size: 12px; color: #666;")
        
        # Connect signals
        self.break_slider.valueChanged.connect(self.on_break_slider_changed)
        self.break_input.textChanged.connect(self.on_break_input_changed)
        
        # Layout for input and label - centered
        input_layout = QVBoxLayout()
        input_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        input_layout.addWidget(self.break_input)
        input_layout.addWidget(self.break_value_label)
        
        break_container.addWidget(break_label)
        break_container.addWidget(self.break_slider, alignment=Qt.AlignmentFlag.AlignCenter)
        break_container.addLayout(input_layout)
        
        duration_layout.addLayout(work_container)
        duration_layout.addLayout(break_container)
        
        # Options in a cleaner layout
        options_layout = QVBoxLayout()
        options_layout.setSpacing(12)
        
        self.auto_start = QCheckBox("Auto-start next cycle")
        self.auto_start.setChecked(self.config.get("auto_start", True))
        self.auto_start.setStyleSheet("font-size: 15px;")
        
        self.theme_toggle = QCheckBox("Dark theme")
        self.theme_toggle.setChecked(self.theme == "dark")
        self.theme_toggle.stateChanged.connect(self.toggle_theme)
        self.theme_toggle.setStyleSheet("font-size: 15px;")
        
        options_layout.addWidget(self.auto_start)
        options_layout.addWidget(self.theme_toggle)
        
        settings_section.addLayout(duration_layout)
        settings_section.addLayout(options_layout)

        # Session statistics
        stats_section = QVBoxLayout()
        stats_section.setSpacing(8)
        
        stats_title = QLabel("SESSION STATS")
        stats_title.setStyleSheet("font-size: 14px; font-weight: bold; color: #666; letter-spacing: 1px;")
        stats_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.stats_label = QLabel("Work: 0 sessions | Break: 0 sessions\nTotal Work: 0:00 | Total Break: 0:00")
        self.stats_label.setStyleSheet("font-size: 13px; text-align: center; color: #666;")
        self.stats_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        stats_section.addWidget(stats_title)
        stats_section.addWidget(self.stats_label)

        # Main action buttons
        button_section = QVBoxLayout()
        button_section.setSpacing(12)
        
        self.start_btn = QPushButton("START")
        self.start_btn.clicked.connect(self.start_timer)
        self.start_btn.setStyleSheet(self.start_btn.styleSheet() + "font-size: 18px; min-height: 35px; letter-spacing: 2px;")
        
        self.stop_btn = QPushButton("PAUSE")
        self.stop_btn.clicked.connect(self.stop_timer)
        self.stop_btn.setStyleSheet(self.stop_btn.styleSheet() + "font-size: 16px; min-height: 30px; letter-spacing: 1px;")
        
        self.reset_btn = QPushButton("RESET")
        self.reset_btn.clicked.connect(self.reset_timer)
        self.reset_btn.setStyleSheet(self.reset_btn.styleSheet() + "font-size: 16px; min-height: 30px; letter-spacing: 1px;")
        
        button_section.addWidget(self.start_btn)
        button_section.addWidget(self.stop_btn)
        button_section.addWidget(self.reset_btn)

        # Assemble all sections
        layout.addLayout(timer_section)
        layout.addSpacing(15)
        layout.addLayout(settings_section)
        layout.addSpacing(15)
        layout.addLayout(stats_section)
        layout.addSpacing(25)
        layout.addLayout(button_section)
        layout.addStretch()  # Push everything to the top

        # Update timer display to show initial work duration
        self.update_display_time()

        # System tray
        self.tray_icon = QSystemTrayIcon(self)
        self.tray_icon.setIcon(QIcon("icon.png"))
        tray_menu = QMenu()
        tray_menu.addAction(QAction("Show", self, triggered=self.show))
        tray_menu.addAction(QAction("Exit", self, triggered=self.close))
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()

    def update_display_time(self):
        """Update the time display when not running"""
        if not self.timer.isActive():
            mins = self.work_slider.value()
            self.time_label.setText(f"{mins:02}:00")

    def on_work_slider_changed(self, value):
        """Handle work slider value change"""
        self.work_input.setText(str(value))

    def on_work_input_changed(self, text):
        """Handle work input text change"""
        try:
            value = int(text)
            if 1 <= value <= 120:
                self.work_slider.setValue(value)
        except ValueError:
            pass

    def on_break_slider_changed(self, value):
        """Handle break slider value change"""
        self.break_input.setText(str(value))

    def on_break_input_changed(self, text):
        """Handle break input text change"""
        try:
            value = int(text)
            if 1 <= value <= 60:
                self.break_slider.setValue(value)
        except ValueError:
            pass

    def start_timer(self):
        self.is_work = True
        self.remaining_time = self.work_slider.value() * 60
        self.label.setText("FOCUS MODE")
        self.update_timer()
        self.timer.start()

    def stop_timer(self):
        self.timer.stop()
        self.label.setText("PAUSED")
        self.update_display_time()

    def reset_timer(self):
        """Reset timer and session stats"""
        self.timer.stop()
        self.is_work = True
        self.remaining_time = 0
        self.label.setText("READY TO FOCUS")
        
        # Reset session stats
        self.work_sessions_completed = 0
        self.break_sessions_completed = 0
        self.total_work_time = 0
        self.total_break_time = 0
        
        # Update displays
        self.update_display_time()
        self.update_stats_display()

    def update_timer(self):
        mins, secs = divmod(self.remaining_time, 60)
        self.time_label.setText(f"{mins:02}:{secs:02}")
        self.remaining_time -= 1
        if self.remaining_time < 0:
            self.timer.stop()
            self.switch_cycle()

    def play_sound_for_10s(self, sound_effect):
        # Only play if the sound source is valid
        if sound_effect.source().isValid():
            sound_effect.setVolume(1.0)  # Max volume
            try:
                sound_effect.setLoopCount(QSoundEffect.Infinite)  # Try using the constant
            except AttributeError:
                sound_effect.setLoopCount(1000)  # Fallback to a large number
            sound_effect.play()
            timer = QTimer(self)
            timer.setSingleShot(True)
            timer.timeout.connect(lambda: sound_effect.stop())
            timer.start(10000)  # 10 seconds

    def switch_cycle(self):
        # Update session stats
        if self.is_work:
            self.work_sessions_completed += 1
            self.total_work_time += self.work_slider.value() * 60
        else:
            self.break_sessions_completed += 1
            self.total_break_time += self.break_slider.value() * 60
        
        self.update_stats_display()
        
        # Switch to opposite cycle
        self.is_work = not self.is_work
        
        if self.is_work:
            self.label.setText("FOCUS MODE")
            self.remaining_time = self.work_slider.value() * 60
            self.play_sound_for_10s(self.break_sound)
        else:
            self.label.setText("BREAK TIME")
            self.remaining_time = self.break_slider.value() * 60
            self.play_sound_for_10s(self.work_sound)
        
        if self.auto_start.isChecked():
            self.timer.start()

    def update_stats_display(self):
        work_hours, work_mins = divmod(self.total_work_time // 60, 60)
        break_hours, break_mins = divmod(self.total_break_time // 60, 60)
        
        work_time_str = f"{work_hours}:{work_mins:02}" if work_hours > 0 else f"{work_mins}:00"
        break_time_str = f"{break_hours}:{break_mins:02}" if break_hours > 0 else f"{break_mins}:00"
        
        stats_text = f"Work: {self.work_sessions_completed} sessions | Break: {self.break_sessions_completed} sessions\n"
        stats_text += f"Total Work: {work_time_str} | Total Break: {break_time_str}"
        
        self.stats_label.setText(stats_text)

    # ---- Theme handling ----
    def toggle_theme(self):
        self.theme = "dark" if self.theme_toggle.isChecked() else "light"
        self.apply_theme(self.theme)
        self.save_theme()

    def apply_theme(self, theme):
        self.setStyleSheet(DARK_STYLE if theme == "dark" else LIGHT_STYLE)

    def save_theme(self):
        try:
            with open("config.json", "r+") as f:
                cfg = json.load(f)
                cfg["theme"] = self.theme
                f.seek(0); f.truncate()
                json.dump(cfg, f, indent=4)
        except Exception as e:
            print("Could not save theme:", e)
