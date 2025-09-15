#!/usr/bin/env python3
import sys
from typing import List

import markdown  # Python-Markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_for_filename, TextLexer


def _render_stub(repo_url: str) -> str:
    content = markdown.markdown("Placeholder README content")
    return f"<html><body><h1>Render of {repo_url}</h1><div>{content}</div></body></html>"


def main(argv: List[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        print("Usage: rendergit <repo-url>", file=sys.stderr)
        return 2
    repo_url = argv[0]
    html = _render_stub(repo_url)
    print(html)
    return 0


if __name__ == "__main__":
    main()
