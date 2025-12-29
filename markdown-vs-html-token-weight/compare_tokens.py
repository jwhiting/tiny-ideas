#!/usr/bin/env python3
"""
Generate fake markdown documents, convert to HTML, and compare token counts.
"""

import random
import statistics
from typing import Dict, List, Tuple

import markdown
import tiktoken
from faker import Faker

fake = Faker()


def generate_markdown_document() -> str:
    """Generate a fake markdown document with various elements."""
    doc_parts = []

    # Title
    doc_parts.append(f"# {fake.sentence(nb_words=random.randint(3, 8)).rstrip('.')}\n")

    # Add random number of sections
    num_sections = random.randint(2, 6)

    for _ in range(num_sections):
        # Section heading
        doc_parts.append(f"\n## {fake.sentence(nb_words=random.randint(2, 5)).rstrip('.')}\n")

        # Add random content types
        content_types = random.randint(1, 4)

        for _ in range(content_types):
            content_type = random.choice([
                'paragraph',
                'list',
                'code_block',
                'blockquote',
                'link',
                'bold_italic'
            ])

            if content_type == 'paragraph':
                doc_parts.append(f"\n{fake.paragraph(nb_sentences=random.randint(2, 5))}\n")

            elif content_type == 'list':
                list_items = random.randint(2, 6)
                doc_parts.append("\n")
                for _ in range(list_items):
                    doc_parts.append(f"- {fake.sentence()}\n")

            elif content_type == 'code_block':
                doc_parts.append(f"\n```python\n")
                doc_parts.append(f"def {fake.word()}():\n")
                doc_parts.append(f"    return {fake.random_int(min=1, max=100)}\n")
                doc_parts.append("```\n")

            elif content_type == 'blockquote':
                doc_parts.append(f"\n> {fake.sentence()}\n")

            elif content_type == 'link':
                doc_parts.append(f"\n[{fake.word()}]({fake.url()})\n")

            elif content_type == 'bold_italic':
                doc_parts.append(f"\n**{fake.sentence()}** and *{fake.sentence()}*\n")

    return "".join(doc_parts)


def count_tokens(text: str, encoding_name: str = "cl100k_base") -> int:
    """Count tokens in text using tiktoken."""
    encoding = tiktoken.get_encoding(encoding_name)
    return len(encoding.encode(text))


def convert_md_to_html(markdown_text: str) -> str:
    """Convert markdown to HTML."""
    return markdown.markdown(markdown_text, extensions=['fenced_code', 'tables'])


def analyze_document(doc_id: int) -> Dict:
    """Generate a document and analyze token counts."""
    md_text = generate_markdown_document()
    html_text = convert_md_to_html(md_text)

    md_tokens = count_tokens(md_text)
    html_tokens = count_tokens(html_text)

    return {
        'id': doc_id,
        'md_length': len(md_text),
        'html_length': len(html_text),
        'md_tokens': md_tokens,
        'html_tokens': html_tokens,
        'token_diff': html_tokens - md_tokens,
        'token_ratio': html_tokens / md_tokens if md_tokens > 0 else 0,
        'char_ratio': len(html_text) / len(md_text) if len(md_text) > 0 else 0
    }


def main():
    """Generate samples and compare token counts."""
    num_samples = 1000
    print(f"Generating {num_samples} markdown documents and comparing token counts...\n")

    results: List[Dict] = []

    for i in range(num_samples):
        if (i + 1) % 100 == 0:
            print(f"Processing document {i + 1}/{num_samples}...")

        results.append(analyze_document(i + 1))

    # Calculate statistics
    md_tokens = [r['md_tokens'] for r in results]
    html_tokens = [r['html_tokens'] for r in results]
    token_diffs = [r['token_diff'] for r in results]
    token_ratios = [r['token_ratio'] for r in results]
    char_ratios = [r['char_ratio'] for r in results]

    print("\n" + "="*70)
    print("RESULTS: Markdown vs HTML Token Count Comparison")
    print("="*70)

    print(f"\nSample size: {num_samples} documents")
    print(f"Encoding: cl100k_base (GPT-3.5/GPT-4)")

    print("\n--- Markdown Tokens ---")
    print(f"  Mean:   {statistics.mean(md_tokens):.2f}")
    print(f"  Median: {statistics.median(md_tokens):.2f}")
    print(f"  Min:    {min(md_tokens)}")
    print(f"  Max:    {max(md_tokens)}")
    print(f"  StdDev: {statistics.stdev(md_tokens):.2f}")

    print("\n--- HTML Tokens ---")
    print(f"  Mean:   {statistics.mean(html_tokens):.2f}")
    print(f"  Median: {statistics.median(html_tokens):.2f}")
    print(f"  Min:    {min(html_tokens)}")
    print(f"  Max:    {max(html_tokens)}")
    print(f"  StdDev: {statistics.stdev(html_tokens):.2f}")

    print("\n--- Token Difference (HTML - Markdown) ---")
    print(f"  Mean:   {statistics.mean(token_diffs):.2f}")
    print(f"  Median: {statistics.median(token_diffs):.2f}")
    print(f"  Min:    {min(token_diffs)}")
    print(f"  Max:    {max(token_diffs)}")

    print("\n--- Token Ratio (HTML/Markdown) ---")
    print(f"  Mean:   {statistics.mean(token_ratios):.2f}x")
    print(f"  Median: {statistics.median(token_ratios):.2f}x")
    print(f"  Min:    {min(token_ratios):.2f}x")
    print(f"  Max:    {max(token_ratios):.2f}x")

    print("\n--- Character Ratio (HTML/Markdown) ---")
    print(f"  Mean:   {statistics.mean(char_ratios):.2f}x")
    print(f"  Median: {statistics.median(char_ratios):.2f}x")

    print("\n--- Key Findings ---")
    avg_increase = statistics.mean(token_ratios)
    if avg_increase > 1:
        print(f"  HTML uses {(avg_increase - 1) * 100:.1f}% MORE tokens than Markdown on average")
    else:
        print(f"  HTML uses {(1 - avg_increase) * 100:.1f}% FEWER tokens than Markdown on average")

    # Find some example cases
    sorted_by_ratio = sorted(results, key=lambda x: x['token_ratio'])

    print("\n--- Example: Smallest HTML/MD ratio ---")
    smallest = sorted_by_ratio[0]
    print(f"  Doc #{smallest['id']}: {smallest['md_tokens']} MD tokens → {smallest['html_tokens']} HTML tokens (ratio: {smallest['token_ratio']:.2f}x)")

    print("\n--- Example: Largest HTML/MD ratio ---")
    largest = sorted_by_ratio[-1]
    print(f"  Doc #{largest['id']}: {largest['md_tokens']} MD tokens → {largest['html_tokens']} HTML tokens (ratio: {largest['token_ratio']:.2f}x)")

    print("\n" + "="*70)


if __name__ == "__main__":
    main()
