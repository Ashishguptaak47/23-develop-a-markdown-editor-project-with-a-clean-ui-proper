import os
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QAction, QFont, QIcon, QTextCursor
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QSplitter,
    QPlainTextEdit, QTextBrowser, QFileDialog, QMessageBox, QStatusBar, QToolBar
)
from src.highlighter import MarkdownHighlighter
from src.utils import convert_markdown_to_html, calculate_text_stats

DEFAULT_MARKDOWN = """# Welcome to Modern Markdown Editor

Edit Markdown on the left and see the **live preview** on the right!

## Features
- Real-time HTML render
- Syntax Highlighting
- Dark / Light Mode
- Document Analytics

```python
def greet(name):
    print(f"Hello, {name}!")
```

> "Markdown makes writing for the web effortless."

| Item | Status |
| --- | --- |
| PySide6 | Ready |
| Markdown | Active |
"""

class MarkdownEditorWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_filepath = None
        self.is_dark_theme = True

        self.setWindowTitle("Markdown Editor - Untitled")
        self.resize(1000, 650)

        self.init_ui()
        self.init_highlighter()
        self.apply_theme()
        self.editor.setPlainText(DEFAULT_MARKDOWN)
        self.update_preview()

    def init_ui(self):
        # Central Widget & Layout
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Splitter for Editor and Preview
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)

        # Text Editor Widget
        self.editor = QPlainTextEdit()
        font = QFont("Consolas", 12)
        self.editor.setFont(font)
        self.editor.textChanged.connect(self.on_text_changed)

        # HTML Live Preview Widget
        self.preview = QTextBrowser()
        self.preview.setOpenExternalLinks(True)

        splitter.addWidget(self.editor)
        splitter.addWidget(self.preview)
        splitter.setSizes([500, 500])

        # Toolbar & Statusbar
        self.create_actions()
        self.create_toolbar()
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)

    def init_highlighter(self):
        self.highlighter = MarkdownHighlighter(self.editor.document(), is_dark=self.is_dark_theme)

    def create_actions(self):
        self.action_new = QAction("New", self, shortcut="Ctrl+N", triggered=self.new_file)
        self.action_open = QAction("Open...", self, shortcut="Ctrl+O", triggered=self.open_file)
        self.action_save = QAction("Save", self, shortcut="Ctrl+S", triggered=self.save_file)
        self.action_export = QAction("Export HTML", self, shortcut="Ctrl+E", triggered=self.export_html)
        
        self.action_bold = QAction("Bold", self, triggered=lambda: self.insert_formatting("**", "**"))
        self.action_italic = QAction("Italic", self, triggered=lambda: self.insert_formatting("*", "*"))
        self.action_header = QAction("H1", self, triggered=lambda: self.insert_formatting("# ", ""))
        self.action_code = QAction("Code", self, triggered=lambda: self.insert_formatting("```\n", "\n```"))
        self.action_quote = QAction("Quote", self, triggered=lambda: self.insert_formatting("> ", ""))
        
        self.action_toggle_theme = QAction("Toggle Theme", self, triggered=self.toggle_theme)

    def create_toolbar(self):
        toolbar = QToolBar("Main Toolbar")
        toolbar.setIconSize(QSize(16, 16))
        self.addToolBar(toolbar)

        toolbar.addAction(self.action_new)
        toolbar.addAction(self.action_open)
        toolbar.addAction(self.action_save)
        toolbar.addAction(self.action_export)
        toolbar.addSeparator()
        toolbar.addAction(self.action_bold)
        toolbar.addAction(self.action_italic)
        toolbar.addAction(self.action_header)
        toolbar.addAction(self.action_code)
        toolbar.addAction(self.action_quote)
        toolbar.addSeparator()
        toolbar.addAction(self.action_toggle_theme)

    def insert_formatting(self, prefix: str, suffix: str):
        cursor = self.editor.textCursor()
        selected_text = cursor.selectedText()
        new_text = f"{prefix}{selected_text}{suffix}"
        cursor.insertText(new_text)

    def on_text_changed(self):
        self.update_preview()
        self.update_status_bar()

    def update_preview(self):
        theme = "dark" if self.is_dark_theme else "light"
        html = convert_markdown_to_html(self.editor.toPlainText(), theme=theme)
        self.preview.setHtml(html)

    def update_status_bar(self):
        stats = calculate_text_stats(self.editor.toPlainText())
        msg = f"Words: {stats['words']} | Chars: {stats['chars']} | Lines: {stats['lines']} | Est. Read Time: {stats['reading_time']} min"
        self.status_bar.showMessage(msg)

    def apply_theme(self):
        if self.is_dark_theme:
            self.setStyleSheet("""
                QMainWindow, QWidget { background-color: #1e1e1e; color: #ffffff; }
                QPlainTextEdit { background-color: #252526; color: #d4d4d4; border: none; padding: 10px; }
                QTextBrowser { background-color: #1e1e1e; border: none; }
                QToolBar { background-color: #333333; border: none; spacing: 5px; padding: 5px; }
                QStatusBar { background-color: #007acc; color: #ffffff; }
            """)
        else:
            self.setStyleSheet("""
                QMainWindow, QWidget { background-color: #ffffff; color: #000000; }
                QPlainTextEdit { background-color: #f8f9fa; color: #212529; border: none; padding: 10px; }
                QTextBrowser { background-color: #ffffff; border: none; }
                QToolBar { background-color: #e9ecef; border: none; spacing: 5px; padding: 5px; }
                QStatusBar { background-color: #0d6efd; color: #ffffff; }
            """)
        self.highlighter.set_dark_mode(self.is_dark_theme)
        self.update_preview()

    def toggle_theme(self):
        self.is_dark_theme = not self.is_dark_theme
        self.apply_theme()

    def new_file(self):
        self.editor.clear()
        self.current_filepath = None
        self.setWindowTitle("Markdown Editor - Untitled")

    def open_file(self):
        filepath, _ = QFileDialog.getOpenFileName(self, "Open Markdown File", "", "Markdown Files (*.md *.markdown);;All Files (*)")
        if filepath:
            with open(filepath, "r", encoding="utf-8") as f:
                self.editor.setPlainText(f.read())
            self.current_filepath = filepath
            self.setWindowTitle(f"Markdown Editor - {os.path.basename(filepath)}")

    def save_file(self):
        if not self.current_filepath:
            filepath, _ = QFileDialog.getSaveFileName(self, "Save Markdown File", "", "Markdown Files (*.md);;All Files (*)")
            if not filepath:
                return
            self.current_filepath = filepath
        
        with open(self.current_filepath, "w", encoding="utf-8") as f:
            f.write(self.editor.toPlainText())
        self.setWindowTitle(f"Markdown Editor - {os.path.basename(self.current_filepath)}")

    def export_html(self):
        filepath, _ = QFileDialog.getSaveFileName(self, "Export HTML File", "", "HTML Files (*.html)")
        if filepath:
            theme = "dark" if self.is_dark_theme else "light"
            html_content = convert_markdown_to_html(self.editor.toPlainText(), theme=theme)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(html_content)
            QMessageBox.information(self, "Export Successful", f"Exported HTML to {filepath}")
