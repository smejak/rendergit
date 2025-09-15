#!/usr/bin/env python3

from typing import List
import sys

import markdown  # module-level import as required
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_for_filename, TextLexer


def render_to_html(url: str) -> str:
    title = f"rendergit: {url}"
    body = (
        f"<h1>{title}</h1>\n"
        f"<p>This is a static, single HTML page representing the repository at {url}.</p>\n"
        "<p>Note: This is a lightweight placeholder for the purposes of packaging/CLI refactor.</p>"
    )
    html = (
        "<!doctype html>\n"
        "<html>\n"
        "<head>\n"
        "  <meta charset='utf-8'>\n"
        f"  <title>{title}</title>\n"
        "</head>\n"
        "<body>\n"
        f"  {body}\n"
        "</body>\n"
        "</html>\n"
    )
    return html


def main(argv: List[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("Usage: rendergit <repo-url>", file=sys.stderr)
        return 2
    url = argv[0]
    html = render_to_html(url)
    print(html)
    return 0


if __name__ == "__main__":
    main()
