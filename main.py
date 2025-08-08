import sys
import json
from PyQt6.QtWidgets import QApplication
from ui_main import FocusApp

def load_config():
    try:
        with open("config.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {
            "work_duration": 25,
            "break_duration": 5,
            "auto_start": True,
            "theme": "dark"
        }

if __name__ == "__main__":
    app = QApplication(sys.argv)
    config = load_config()
    window = FocusApp(config)
    window.show()
    sys.exit(app.exec())
