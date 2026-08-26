import sys
from PySide6.QtWidgets import QApplication
from src.editor import MarkdownEditorWindow

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Markdown Editor")
    
    window = MarkdownEditorWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
