# Markdown vs HTML Token Count Comparison

This project generates fake markdown documents, converts them to HTML, and compares token counts between the two formats using tiktoken (OpenAI's tokenizer).

## Purpose

Understand the token overhead of HTML compared to Markdown when sending content to LLMs like GPT-4.

## Installation

This project uses [uv](https://github.com/astral-sh/uv) for package management:

```bash
# Install dependencies
uv sync
```

## Usage

Run the comparison script:

```bash
# Using uv
uv run compare_tokens.py

# Or activate the virtual environment
source .venv/bin/activate
python compare_tokens.py
```

## What it does

1. Generates 1000 fake markdown documents with varied content:
   - Headings (H1, H2)
   - Paragraphs
   - Lists
   - Code blocks
   - Blockquotes
   - Links
   - Bold/italic text

2. Converts each document to HTML using the `markdown` library

3. Counts tokens in both formats using tiktoken's `cl100k_base` encoding (used by GPT-3.5/GPT-4)

4. Provides statistical analysis:
   - Mean/median/min/max token counts
   - Token count differences
   - HTML/Markdown ratios
   - Character count ratios

## Dependencies

- `tiktoken` - OpenAI's tokenizer
- `markdown` - Markdown to HTML conversion
- `faker` - Generate fake content
