import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.utils import convert_markdown_to_html, calculate_text_stats

def test_calculate_text_stats():
    sample_text = "Hello world! This is a test markdown text.\nSecond line here."
    stats = calculate_text_stats(sample_text)
    assert stats["words"] == 9
    assert stats["lines"] == 2
    assert stats["chars"] == len(sample_text)
    assert stats["reading_time"] == 1

def test_convert_markdown_to_html():
    sample_md = "# Title\n\nThis is **bold** and *italic*."
    html_dark = convert_markdown_to_html(sample_md, theme="dark")
    assert "<h1>Title</h1>" in html_dark
    assert "<strong>bold</strong>" in html_dark
    assert "<em>italic</em>" in html_dark
    assert "#1e1e1e" in html_dark

    html_light = convert_markdown_to_html(sample_md, theme="light")
    assert "#ffffff" in html_light

def test_gui_initialization():
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    from PySide6.QtWidgets import QApplication
    from src.editor import MarkdownEditorWindow

    app = QApplication.instance() or QApplication([])
    window = MarkdownEditorWindow()
    assert window.windowTitle().startswith("Markdown Editor")
    assert window.editor.toPlainText().startswith("# Welcome")
