"""
Main GUI Window for AI Code Debugger + Explainer
"""

import sys
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                            QTextEdit, QPushButton, QLabel, QSplitter, 
                            QTabWidget, QMenuBar, QStatusBar, QFileDialog,
                            QMessageBox, QProgressBar, QComboBox, QGroupBox)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QIcon, QPalette, QColor

from core.code_analyzer import CodeAnalyzer
from core.explanation_engine import ExplanationEngine
from utils.config import Config

class AnalysisThread(QThread):
    """Background thread for code analysis"""
    analysis_complete = pyqtSignal(dict)
    error_occurred = pyqtSignal(str)
    
    def __init__(self, analyzer, code, language):
        super().__init__()
        self.analyzer = analyzer
        self.code = code
        self.language = language
    
    def run(self):
        try:
            results = self.analyzer.analyze_code(self.code, self.language)
            self.analysis_complete.emit(results)
        except Exception as e:
            self.error_occurred.emit(str(e))

class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self, config):
        super().__init__()
        self.config = config
        self.analyzer = CodeAnalyzer()
        self.explanation_engine = ExplanationEngine()
        self.current_file = None
        
        self.init_ui()
        self.setup_connections()
    
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("AI Code Debugger + Explainer - Engineering Students")
        self.setGeometry(100, 100, 1400, 900)
        
        # Set modern color scheme
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QTextEdit {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 4px;
                padding: 8px;
                font-family: 'Consolas', 'Monaco', monospace;
                font-size: 12px;
            }
            QPushButton {
                background-color: #007acc;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #005a9e;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #ddd;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Create menu bar
        self.create_menu_bar()
        
        # Create toolbar
        self.create_toolbar()
        
        # Create main content area with splitter
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)
        
        # Left panel - Code input
        left_panel = self.create_left_panel()
        splitter.addWidget(left_panel)
        
        # Right panel - Results
        right_panel = self.create_right_panel()
        splitter.addWidget(right_panel)
        
        # Set splitter sizes (40% left, 60% right)
        splitter.setSizes([560, 840])
        
        # Create status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready to analyze code")
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.status_bar.addPermanentWidget(self.progress_bar)
    
    def create_menu_bar(self):
        """Create the menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu('File')
        
        open_action = file_menu.addAction('Open File')
        open_action.setShortcut('Ctrl+O')
        open_action.triggered.connect(self.open_file)
        
        save_action = file_menu.addAction('Save Code')
        save_action.setShortcut('Ctrl+S')
        save_action.triggered.connect(self.save_code)
        
        file_menu.addSeparator()
        
        exit_action = file_menu.addAction('Exit')
        exit_action.setShortcut('Ctrl+Q')
        exit_action.triggered.connect(self.close)
        
        # Tools menu
        tools_menu = menubar.addMenu('Tools')
        
        analyze_action = tools_menu.addAction('Analyze Code')
        analyze_action.setShortcut('F5')
        analyze_action.triggered.connect(self.analyze_code)
        
        clear_action = tools_menu.addAction('Clear All')
        clear_action.setShortcut('Ctrl+L')
        clear_action.triggered.connect(self.clear_all)
        
        # Help menu
        help_menu = menubar.addMenu('Help')
        
        about_action = help_menu.addAction('About')
        about_action.triggered.connect(self.show_about)
        
        tutorial_action = help_menu.addAction('Tutorial')
        tutorial_action.triggered.connect(self.show_tutorial)
    
    def create_toolbar(self):
        """Create the toolbar"""
        toolbar = self.addToolBar('Main')
        
        # Language selector
        self.language_combo = QComboBox()
        self.language_combo.addItems(['Python', 'C++', 'Java', 'JavaScript', 'C'])
        self.language_combo.setCurrentText('Python')
        toolbar.addWidget(QLabel('Language:'))
        toolbar.addWidget(self.language_combo)
        
        toolbar.addSeparator()
        
        # Action buttons
        analyze_btn = QPushButton('Analyze Code')
        analyze_btn.clicked.connect(self.analyze_code)
        toolbar.addWidget(analyze_btn)
        
        clear_btn = QPushButton('Clear')
        clear_btn.clicked.connect(self.clear_all)
        toolbar.addWidget(clear_btn)
    
    def create_left_panel(self):
        """Create the left panel with code input"""
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        
        # Code input group
        code_group = QGroupBox("Code Input")
        code_layout = QVBoxLayout(code_group)
        
        # File info label
        self.file_label = QLabel("No file selected")
        code_layout.addWidget(self.file_label)
        
        # Code editor
        self.code_editor = QTextEdit()
        self.code_editor.setPlaceholderText("Enter your code here or open a file...")
        self.code_editor.setMinimumHeight(400)
        code_layout.addWidget(self.code_editor)
        
        left_layout.addWidget(code_group)
        
        return left_widget
    
    def create_right_panel(self):
        """Create the right panel with results"""
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        
        # Results tabs
        self.results_tabs = QTabWidget()
        
        # Debug tab
        self.debug_tab = QTextEdit()
        self.debug_tab.setReadOnly(True)
        self.results_tabs.addTab(self.debug_tab, "Debug Analysis")
        
        # Explanation tab
        self.explanation_tab = QTextEdit()
        self.explanation_tab.setReadOnly(True)
        self.results_tabs.addTab(self.explanation_tab, "Code Explanation")
        
        # Suggestions tab
        self.suggestions_tab = QTextEdit()
        self.suggestions_tab.setReadOnly(True)
        self.results_tabs.addTab(self.suggestions_tab, "Improvement Suggestions")
        
        # Learning resources tab
        self.resources_tab = QTextEdit()
        self.resources_tab.setReadOnly(True)
        self.results_tabs.addTab(self.resources_tab, "Learning Resources")
        
        right_layout.addWidget(self.results_tabs)
        
        return right_widget
    
    def setup_connections(self):
        """Setup signal connections"""
        # Code editor text change
        self.code_editor.textChanged.connect(self.on_code_changed)
    
    def on_code_changed(self):
        """Handle code editor text changes"""
        # Update status to show code length
        code = self.code_editor.toPlainText()
        lines = len(code.split('\n')) if code else 0
        chars = len(code)
        self.status_bar.showMessage(f"Lines: {lines}, Characters: {chars}")
    
    def open_file(self):
        """Open a code file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open Code File", "", 
            "Python Files (*.py);;C++ Files (*.cpp *.h);;Java Files (*.java);;JavaScript Files (*.js);;C Files (*.c *.h);;All Files (*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.code_editor.setPlainText(content)
                    self.current_file = file_path
                    
                    # Update file label
                    self.file_label.setText(f"File: {os.path.basename(file_path)}")
                    
                    # Auto-detect language from extension
                    ext = os.path.splitext(file_path)[1].lower()
                    language_map = {
                        '.py': 'Python',
                        '.cpp': 'C++',
                        '.h': 'C++',
                        '.java': 'Java',
                        '.js': 'JavaScript',
                        '.c': 'C'
                    }
                    if ext in language_map:
                        self.language_combo.setCurrentText(language_map[ext])
                    
                    self.status_bar.showMessage(f"Opened: {file_path}")
                    
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to open file: {str(e)}")
    
    def save_code(self):
        """Save the current code"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Code File", "", 
            "Python Files (*.py);;C++ Files (*.cpp);;Java Files (*.java);;JavaScript Files (*.js);;C Files (*.c);;All Files (*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(self.code_editor.toPlainText())
                    self.status_bar.showMessage(f"Saved: {file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to save file: {str(e)}")
    
    def analyze_code(self):
        """Analyze the current code"""
        code = self.code_editor.toPlainText()
        
        if not code.strip():
            QMessageBox.warning(self, "Warning", "Please enter some code to analyze")
            return
        
        language = self.language_combo.currentText()
        
        # Show progress
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        self.status_bar.showMessage("Analyzing code...")
        
        # Start analysis in background thread
        self.analysis_thread = AnalysisThread(self.analyzer, code, language)
        self.analysis_thread.analysis_complete.connect(self.on_analysis_complete)
        self.analysis_thread.error_occurred.connect(self.on_analysis_error)
        self.analysis_thread.start()
    
    def on_analysis_complete(self, results):
        """Handle analysis completion"""
        self.progress_bar.setVisible(False)
        self.status_bar.showMessage("Analysis complete")
        
        # Update debug tab
        debug_output = self.format_debug_results(results.get('debug', {}))
        self.debug_tab.setHtml(debug_output)
        
        # Update explanation tab
        explanation = self.explanation_engine.explain_code(
            self.code_editor.toPlainText(), 
            self.language_combo.currentText(),
            results
        )
        self.explanation_tab.setHtml(explanation)
        
        # Update suggestions tab
        suggestions = self.format_suggestions(results.get('suggestions', []))
        self.suggestions_tab.setHtml(suggestions)
        
        # Update resources tab
        resources = self.explanation_engine.get_learning_resources(
            self.language_combo.currentText(),
            results.get('concepts', [])
        )
        self.resources_tab.setHtml(resources)
    
    def on_analysis_error(self, error_message):
        """Handle analysis error"""
        self.progress_bar.setVisible(False)
        self.status_bar.showMessage("Analysis failed")
        QMessageBox.critical(self, "Analysis Error", f"Failed to analyze code: {error_message}")
    
    def format_debug_results(self, debug_results):
        """Format debug results for display"""
        html = "<html><body style='font-family: Arial, sans-serif;'>"
        html += "<h2>🔍 Debug Analysis Results</h2>"
        
        if debug_results.get('errors'):
            html += "<h3 style='color: red;'>❌ Errors Found:</h3>"
            for error in debug_results['errors']:
                html += f"<div style='background-color: #ffe6e6; padding: 10px; margin: 5px 0; border-left: 4px solid red;'>"
                html += f"<strong>Line {error.get('line', '?')}:</strong> {error.get('message', 'Unknown error')}"
                html += "</div>"
        
        if debug_results.get('warnings'):
            html += "<h3 style='color: orange;'>⚠️ Warnings:</h3>"
            for warning in debug_results['warnings']:
                html += f"<div style='background-color: #fff3cd; padding: 10px; margin: 5px 0; border-left: 4px solid orange;'>"
                html += f"<strong>Line {warning.get('line', '?')}:</strong> {warning.get('message', 'Unknown warning')}"
                html += "</div>"
        
        if not debug_results.get('errors') and not debug_results.get('warnings'):
            html += "<div style='background-color: #d4edda; padding: 15px; border-left: 4px solid green;'>"
            html += "<h3 style='color: green;'>✅ No issues found!</h3>"
            html += "<p>Your code looks good. No syntax errors or common issues detected.</p>"
            html += "</div>"
        
        html += "</body></html>"
        return html
    
    def format_suggestions(self, suggestions):
        """Format improvement suggestions"""
        html = "<html><body style='font-family: Arial, sans-serif;'>"
        html += "<h2>💡 Improvement Suggestions</h2>"
        
        if suggestions:
            for i, suggestion in enumerate(suggestions, 1):
                html += f"<div style='background-color: #e7f3ff; padding: 15px; margin: 10px 0; border-radius: 5px;'>"
                html += f"<h3>{i}. {suggestion.get('title', 'Suggestion')}</h3>"
                html += f"<p>{suggestion.get('description', '')}</p>"
                if suggestion.get('example'):
                    html += f"<pre style='background-color: #f8f9fa; padding: 10px; border-radius: 3px; overflow-x: auto;'>"
                    html += f"<code>{suggestion['example']}</code></pre>"
                html += "</div>"
        else:
            html += "<p>No specific suggestions at this time. Your code follows good practices!</p>"
        
        html += "</body></html>"
        return html
    
    def clear_all(self):
        """Clear all input and output"""
        self.code_editor.clear()
        self.debug_tab.clear()
        self.explanation_tab.clear()
        self.suggestions_tab.clear()
        self.resources_tab.clear()
        self.current_file = None
        self.file_label.setText("No file selected")
        self.status_bar.showMessage("Ready to analyze code")
    
    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(self, "About", 
            "AI Code Debugger + Explainer v1.0\n\n"
            "A comprehensive tool for engineering students in India\n"
            "to debug, understand, and improve their code.\n\n"
            "Features:\n"
            "• Real-time code analysis\n"
            "• Detailed explanations\n"
            "• Learning resources\n"
            "• Improvement suggestions\n\n"
            "Developed for Engineering Education")
    
    def show_tutorial(self):
        """Show tutorial dialog"""
        tutorial_text = """
        <h2>How to Use AI Code Debugger + Explainer</h2>
        
        <h3>1. Input Your Code</h3>
        <ul>
            <li>Type your code directly in the editor</li>
            <li>Or open a file using File → Open</li>
            <li>Select the appropriate programming language</li>
        </ul>
        
        <h3>2. Analyze Your Code</h3>
        <ul>
            <li>Click "Analyze Code" button or press F5</li>
            <li>Wait for the analysis to complete</li>
            <li>Review results in different tabs</li>
        </ul>
        
        <h3>3. Review Results</h3>
        <ul>
            <li><strong>Debug Analysis:</strong> Find errors and warnings</li>
            <li><strong>Code Explanation:</strong> Understand what your code does</li>
            <li><strong>Improvement Suggestions:</strong> Learn best practices</li>
            <li><strong>Learning Resources:</strong> Get relevant study materials</li>
        </ul>
        
        <h3>4. Learn and Improve</h3>
        <ul>
            <li>Read the explanations carefully</li>
            <li>Follow the suggestions</li>
            <li>Check the learning resources</li>
            <li>Practice with similar examples</li>
        </ul>
        """
        
        msg = QMessageBox()
        msg.setWindowTitle("Tutorial")
        msg.setTextFormat(Qt.RichText)
        msg.setText(tutorial_text)
        msg.exec_()
