from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QStackedWidget,
    QHBoxLayout, QVBoxLayout, 
    QPushButton, QLabel, QLineEdit,
)
import sys
import os
from utilities.log_util import Log

class AppService(QApplication):
    def __init__(self, sys_argv=sys.argv):
        super().__init__(sys_argv)
        self.window = QMainWindow()
        self.set_central_widget()

    def start_service(self):
        try:
            self.window.show()
            Log().log_type("info").time_stamp().location().message("Application started successfully.")
        except Exception as e:
            Log().log_type("error").time_stamp().location().message(f"Error starting application: {e}")
        sys.exit(self.exec())
        return self

    def set_central_widget(self):
        try:
            widget = QWidget()
            self.master_layout = QVBoxLayout(widget)
            self.window.setCentralWidget(widget)
            Log().log_type("info").time_stamp().location().message("Central widget set successfully.")
        except Exception as e:
            Log().log_type("error").time_stamp().location().message(f"Error setting central widget: {e}")
        return self

    def set_stack_widget(self):
        try:
            self.stack = QStackedWidget()
            self.master_layout.addWidget(self.stack)
            Log().log_type("info").time_stamp().location().message("Stack widget set successfully.")
        except Exception as e:
            Log().log_type("error").time_stamp().location().message(f"Error setting stack widget: {e}")
        return self