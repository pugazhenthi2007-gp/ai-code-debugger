#!/usr/bin/env python3
"""
AI Code Debugger + Explainer for Engineering Students
Main Application Entry Point
"""

import sys
import os
from pathlib import Path

# Add src directory to Python path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from gui.main_window import MainWindow
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QTranslator, QLocale
from utils.config import Config

def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    
    # Load configuration
    config = Config()
    
    # Set application properties
    app.setApplicationName("AI Code Debugger + Explainer")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("Engineering Education Tools")
    
    # Create and show main window
    window = MainWindow(config)
    window.show()
    
    # Start the application event loop
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
