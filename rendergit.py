from typing import List
import markdown  # Python-Markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_for_filename, TextLexer


def render_to_html(chunks: List[str]) -> str:
    content = "\n".join(chunks)
    html_body = markdown.markdown(content)
    return f"<html><body>{html_body}</body></html>"


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print("Usage: rendergit <repo-url>", file=sys.stderr)
        return 1
    repo_url = sys.argv[1]
    html = render_to_html([f"# Repository: {repo_url}"])
    # In a full implementation we'd write to a file; here we just print a stub.
    print(f"Rendered {repo_url} (stub).")
    return 0


if __name__ == "__main__":
    main()
