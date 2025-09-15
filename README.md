# rendergit

> Just show me the code.

Tired of clicking around complex file hierarchies of GitHub repos? Do you want to see all of the code on a single, static HTML page? Enter `rendergit`. Flatten any GitHub repository into a single, static HTML page with syntax highlighting, markdown rendering, and a clean sidebar navigation. Perfect for code review, exploration, and an instant Ctrl+F experience.

## uv usage

Install via uv tool and run the CLI against a repo:

```bash
uv tool install git+https://github.com/karpathy/rendergit
rendergit https://github.com/karpathy/nanogpt
```

## Features

- Dual view modes - toggle between Human and LLM views
- Syntax highlighting for code files via Pygments
- Markdown rendering for README files and docs
- Sidebar navigation and a lightweight, static HTML output

## License

Apache 2.0 go nuts
