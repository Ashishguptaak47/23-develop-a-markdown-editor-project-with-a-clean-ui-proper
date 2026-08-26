from PySide6.QtCore import QRegularExpression
from PySide6.QtGui import QSyntaxHighlighter, QTextCharFormat, QColor, QFont

class MarkdownHighlighter(QSyntaxHighlighter):
    """Provides real-time syntax highlighting for Markdown text editor."""
    def __init__(self, parent=None, is_dark: bool = True):
        super().__init__(parent)
        self.is_dark = is_dark
        self.rules = []
        self.init_rules()

    def set_dark_mode(self, is_dark: bool):
        self.is_dark = is_dark
        self.init_rules()
        self.rehighlight()

    def init_rules(self):
        self.rules = []
        
        header_color = QColor("#569CD6") if self.is_dark else QColor("#0000FF")
        bold_color = QColor("#4EC9B0") if self.is_dark else QColor("#2B91AF")
        italic_color = QColor("#CE9178") if self.is_dark else QColor("#A31515")
        code_color = QColor("#DCDCAA") if self.is_dark else QColor("#795E26")
        link_color = QColor("#3794FF") if self.is_dark else QColor("#0066CC")
        quote_color = QColor("#6A9955") if self.is_dark else QColor("#008000")

        # Header format (# Header)
        header_fmt = QTextCharFormat()
        header_fmt.setForeground(header_color)
        header_fmt.setFontWeight(QFont.Bold)
        self.rules.append((QRegularExpression(r"^#{1,6}\s+.*$"), header_fmt))

        # Bold format (**bold**)
        bold_fmt = QTextCharFormat()
        bold_fmt.setFontWeight(QFont.Bold)
        bold_fmt.setForeground(bold_color)
        self.rules.append((QRegularExpression(r"\*\*.*?\*\*"), bold_fmt))

        # Italic format (*italic*)
        italic_fmt = QTextCharFormat()
        italic_fmt.setFontItalic(True)
        italic_fmt.setForeground(italic_color)
        self.rules.append((QRegularExpression(r"\*.*?\*"), italic_fmt))

        # Inline Code (`code`)
        code_fmt = QTextCharFormat()
        code_fmt.setForeground(code_color)
        code_fmt.setFontFamily("Consolas")
        self.rules.append((QRegularExpression(r"`.*?`"), code_fmt))

        # Link format ([text](url))
        link_fmt = QTextCharFormat()
        link_fmt.setForeground(link_color)
        self.rules.append((QRegularExpression(r"\[.*?\]\(.*?\)"), link_fmt))

        # Quote format (> quote)
        quote_fmt = QTextCharFormat()
        quote_fmt.setForeground(quote_color)
        self.rules.append((QRegularExpression(r"^>\s+.*$"), quote_fmt))

    def highlightBlock(self, text: str):
        for regex, fmt in self.rules:
            iterator = regex.globalMatch(text)
            while iterator.hasNext():
                match = iterator.next()
                self.setFormat(match.capturedStart(), match.capturedLength(), fmt)
