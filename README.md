# rendergit

> Just show me the code.

Tired of clicking around complex file hierarchies of GitHub repos? Do you just want to see all of the code on a single, static HTML page with syntax highlighting, markdown rendering, and a clean sidebar navigation? Enter `rendergit`. Flatten any GitHub repository into a single, static HTML page with syntax highlighting, markdown rendering, and a clean sidebar navigation.

## Basic usage

Git clone / pip install this repo somewhere:

```bash
git clone https://github.com/karpathy/rendergit
pip install -e .
```

Now you can just `rendergit` any GitHub url e.g.:

```bash
rendergit https://github.com/karpathy/nanoGPT
```

The code will:
1. Clone the repo to a temporary directory
2. Render its source code into a single static temporary HTML file
3. Automatically open the file in your browser

Once open, you can toggle between two views:
- **👤 Human View**: Browse with syntax highlighting, sidebar navigation, visual goodies
- **🤖 LLM View**: Copy the entire codebase as CXML text to paste into Claude, ChatGPT, etc.

There's a few other smaller options, see the code.

## uv usage

```bash
uv tool install git+https://github.com/karpathy/rendergit
rendergit https://github.com/karpathy/nanogpt
```

## Features

- Dual view modes - Human and LLM
- Syntax highlighting for code files via Pygments
- Markdown rendering for README/docs
- Skips binaries and oversized files
- Directory tree at the top
- Sidebar navigation with file links and sizes
- Responsive design
- Ctrl-F search across all files

## Contributing

I vibe coded this utility a few months ago but I keep using it very often so I figured I'd just share it. I don't super intent to maintain or support it though.

## License

BSD 3-Clause
