# rendergit

> A tool to flatten a GitHub repository into a single, static HTML page for fast skim-and-search.

Basic usage

```bash
git clone https://github.com/karpathy/rendergit
pip install -e .
rendergit https://github.com/karpathy/nanoGPT
```

uv usage

```bash
uv tool install git+https://github.com/karpathy/rendergit
rendergit https://github.com/karpathy/nanogpt
```

## Features

- Dual view modes - toggle between Human and LLM views
  - Human View: Pretty interface with syntax highlighting and navigation
  - LLM View: Raw CXML text format - copyable for Claude/ChatGPT-style workflows
- Syntax highlighting for code files via Pygments
- Markdown rendering for README files and docs
- Smart filtering - skips binaries and oversized files
- Directory tree overview at the top
- Sidebar navigation with file links and sizes
- Responsive design for mobile
- Search-friendly - Ctrl+F across all files

Contributing

I vibe coded this utility a few months ago but I keep using it very often so I figured I'd just share it. I don't super intend to maintain or support it though.

License

Apache 2.0 go nuts
