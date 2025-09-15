#!/usr/bin/env python3
"""
Render a GitHub repository into a single static HTML page.

This is a simplified implementation used for packaging/demo purposes.
"""

import sys
import os
import subprocess
import tempfile
import shutil
from pathlib import Path

import markdown  # Direct import of the Markdown package


def render_html_from_repo(repo_url: str, output_html: str) -> int:
    tmpdir = tempfile.mkdtemp(prefix="rendergit_")
    try:
        subprocess.run(["git", "clone", "--depth", "1", repo_url, tmpdir],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        readme_path = None
        for fname in ("README.md", "README.rst", "README.txt"):
            p = Path(tmpdir) / fname
            if p.exists():
                readme_path = p
                break
        body = ""
        if readme_path:
            md = readme_path.read_text(encoding="utf-8", errors="ignore")
            body = markdown.markdown(md)
        html = (
            "<!doctype html>\n"
            "<html>\n"
            "<head>\n"
            "  <meta charset=\"utf-8\" />\n"
            "  <title>rendergit</title>\n"
            "  <style>\n"
            "    body { font-family: sans-serif; padding: 20px; }\n"
            "    .sidebar { float: left; width: 240px; margin-right: 20px; }\n"
            "    main { margin-left: 260px; }\n"
            "  </style>\n"
            "</head>\n"
            "<body>\n"
            "  <div class=\"sidebar\"><strong>Repository</strong><br>{}</div>\n"
            "  <main>{}</main>\n"
            "</body>\n"
            "</html>\n"
        ).format(repo_url, body or "<p>No README.md found.</p>")
        Path(output_html).parent.mkdir(parents=True, exist_ok=True)
        with open(output_html, "w", encoding="utf-8") as f:
            f.write(html)
        return 0
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def main(argv=None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    if not argv or argv[0] in ("-h", "--help"):
        print("Usage: rendergit <repo_url> [-o output.html]", file=sys.stderr)
        return 2
    repo_url = argv[0]
    output_path = None
    i = 1
    while i < len(argv):
        if argv[i] in ("-o", "--output") and i + 1 < len(argv):
            output_path = argv[i + 1]
            i += 2
        else:
            i += 1
    if output_path is None:
        output_path = os.path.join(tempfile.gettempdir(), "rendergit_output.html")
    return render_html_from_repo(repo_url, output_path)


if __name__ == "__main__":
    main()
