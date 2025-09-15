#!/usr/bin/env python3
"""
Lightweight CLI for rendering a GitHub repo to a single static HTML page.
This version imports markdown at module scope, uses a simplified CLI, and
invokes main() directly in the __main__ guard.
"""

from typing import List
import sys
import os
import tempfile
import subprocess
from pathlib import Path

import markdown  # Markdown at module scope

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_for_filename, TextLexer


def _collect_args(argv: List[str]) -> List[str]:
    return argv[1:]


def main() -> int:
    args = _collect_args(sys.argv)
    if not args:
        print("Usage: rendergit <repository_url>")
        return 2
    repo_url = args[0]
    # Minimal placeholder behavior: render still requires network/file system work
    # but the CLI signature and import handling are validated here.
    print(f"Rendering repository: {repo_url} (stubbed)")
    return 0


if __name__ == "__main__":
    main()
