# rendergit

> Just show me the code.

Tired of clicking around code hierarchies on GitHub? You want a single, static HTML page that shows the entire repo at a glance. Enter `rendergit`. Flatten any GitHub repository into a single, static HTML page with syntax highlighting, Markdown rendering, and a clean sidebar navigation. Perfect for code review, exploration, and an instant Ctrl+F experience.

## uv usage

Install via uv tool and run:

```bash
uv tool install git+https://github.com/karpathy/rendergit
rendergit https://github.com/karpathy/nanogpt
```

## Features

- Dual view modes - Human and LLM views
- Syntax highlighting with Pygments
- Markdown rendering for docs
- Sidebar navigation
- Quick search across files

## Basic usage

Git clone / pip install this repo somewhere:

```bash
git clone https://github.com/karpathy/rendergit
pip install -e .
```

Now you can just render a repo e.g.:

```bash
rendergit https://github.com/karpathy/nanoGPT
```

The code will be rendered into a single HTML page for quick skimming.

## Contributing

I vibe coded this utility a few months ago but I keep using it very often so I figured I'd just share it. I don't super intend to maintain or support it though.

## License

Apache 2.0 go nuts

