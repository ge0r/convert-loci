#!/usr/bin/env python3
"""
Convert loci string to formatted quiz format.

This module converts a loci string into a formatted quiz where each item
is presented with its previous and next neighbors, with the current item
replaced by underscores.
"""

import re


def convert_loci(loci: str) -> str:
    """
    Convert a loci string to formatted quiz entries.

    Args:
        loci: Input string in format "=(Title) 1. item1 2. item2 ...="

    Returns:
        Formatted string with quiz entries, each showing previous item,
        current item as ___, and next item.
    """
    pattern = r'=\(([^)]+)\)\s+(.+)='
    match = re.match(pattern, loci.strip())

    if not match:
        return ""

    title = match.group(1)
    items_text = match.group(2)

    item_pattern = r'(\d+)\.\s+(.+?)(?=\s+\d+\.|$)'
    items = []

    for item_match in re.finditer(item_pattern, items_text):
        number = int(item_match.group(1))
        item = item_match.group(2).strip()
        items.append((number, item))

    if not items:
        return ""

    result_lines = []

    for i, (num, item) in enumerate(items):
        if i == 0:
            if len(items) > 1:
                next_num, next_item = items[1]
                line = f"=({title}) {num}. ___ - {next_num}. {next_item}="
            else:
                line = f"=({title}) {num}. ___="
        elif i == len(items) - 1:
            prev_num, prev_item = items[i - 1]
            line = f"=({title}) {prev_num}. {prev_item} - {num}. ___="
        else:
            prev_num, prev_item = items[i - 1]
            next_num, next_item = items[i + 1]
            line = f"=({title}) {prev_num}. {prev_item} - {num}. ___ - {next_num}. {next_item}="

        result_lines.append(f"- {line}")
        result_lines.append(f"  {item}")

    return "\n".join(result_lines)


def parse_input_file(filepath: str) -> str:
    """
    Parse input.txt file and convert all sections to formatted quiz entries.

    Args:
        filepath: Path to the input file

    Returns:
        Combined string with all quiz entries from all sections
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    sections = []
    current_title = None
    current_items = []

    for line in content.split('\n'):
        line = line.strip()

        if not line:
            continue

        if line.startswith('**'):
            if current_title and current_items:
                items_str = ' '.join([f"{num}. {item}" for num, item in current_items])
                loci_str = f"=({current_title}) {items_str}="
                sections.append(convert_loci(loci_str))

            current_title = line[2:].strip()
            current_items = []

        elif line.startswith('*'):
            continue

        elif line and current_title:
            match = re.match(r'(\d+)\.\s+(.+)', line)
            if match:
                number = int(match.group(1))
                item = match.group(2).strip()
                current_items.append((number, item))

    if current_title and current_items:
        items_str = ' '.join([f"{num}. {item}" for num, item in current_items])
        loci_str = f"=({current_title}) {items_str}="
        sections.append(convert_loci(loci_str))

    return "\n\n".join(sections)


def main() -> None:
    """Read input.txt and output formatted quiz entries."""
    output = parse_input_file("input.txt")
    print(output)


if __name__ == "__main__":
    main()
