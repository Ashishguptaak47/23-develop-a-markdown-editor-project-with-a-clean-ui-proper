import re
import markdown
from typing import Dict, Any

def convert_markdown_to_html(md_text: str, theme: str = "dark") -> str:
    """Converts raw markdown string into standard HTML with embedded CSS theme styling."""
    bg_color = "#1e1e1e" if theme == "dark" else "#ffffff"
    text_color = "#d4d4d4" if theme == "dark" else "#333333"
    code_bg = "#2d2d2d" if theme == "dark" else "#f4f4f4"
    border_color = "#404040" if theme == "dark" else "#e0e0e0"

    html_body = markdown.markdown(
        md_text,
        extensions=["extra", "codehilite", "tables", "fenced_code", "toc"]
    )

    style = f"""
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            font-size: 14px;
            line-height: 1.6;
            color: {text_color};
            background-color: {bg_color};
            padding: 16px;
        }}
        h1, h2, h3, h4, h5, h6 {{
            border-bottom: 1px solid {border_color};
            padding-bottom: 0.3em;
            margin-top: 24px;
            margin-bottom: 16px;
        }}
        code {{
            font-family: 'Consolas', 'Courier New', monospace;
            background-color: {code_bg};
            padding: 0.2em 0.4em;
            border-radius: 3px;
        }}
        pre {{
            background-color: {code_bg};
            padding: 12px;
            overflow: auto;
            border-radius: 5px;
        }}
        pre code {{
            padding: 0;
            background-color: transparent;
        }}
        blockquote {{
            border-left: 4px solid #007acc;
            padding: 0 1em;
            color: #888888;
            margin: 0;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin-bottom: 16px;
        }}
        table th, table td {{
            padding: 6px 13px;
            border: 1px solid {border_color};
        }}
        table tr:nth-child(2n) {{
            background-color: {code_bg};
        }}
    </style>
    """
    return f"<!DOCTYPE html><html><head>{style}</head><body>{html_body}</body></html>"


def calculate_text_stats(text: str) -> Dict[str, Any]:
    """Calculates words, characters, line counts, and estimated reading time."""
    words = len(re.findall(r'\w+', text))
    chars = len(text)
    lines = len(text.splitlines()) if text else 0
    reading_time_min = max(1, round(words / 200)) if words > 0 else 0
    return {
        "words": words,
        "chars": chars,
        "lines": lines,
        "reading_time": reading_time_min
    }
