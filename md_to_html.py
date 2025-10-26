import os
import sys
import argparse
import markdown
from pathlib import Path

def convert_md_to_html(md_content, extensions=None):
    """
    Converts Markdown content to HTML.

    Parameters:
        md_content (str): The Markdown content as a string.
        extensions (list, optional): List of Markdown extensions to use.

    Returns:
        str: The converted HTML content.
    """
    if extensions is None:
        extensions = ['extra', 'toc', 'codehilite']
    html = markdown.markdown(md_content, extensions=extensions)
    return html

def add_html_template(html_content, title="Document"):
    """
    Wraps HTML content with basic HTML structure.

    Parameters:
        html_content (str): The HTML content to wrap.
        title (str): The title of the HTML document.

    Returns:
        str: The full HTML document as a string.
    """
    template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{title}</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 40px;
            line-height: 1.6;
        }}
        pre {{
            background-color: #f4f4f4;
            padding: 10px;
            overflow-x: auto;
        }}
        code {{
            background-color: #f4f4f4;
            padding: 2px 4px;
            border-radius: 4px;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
        }}
        th, td {{
            border: 1px solid #dddddd;
            text-align: left;
            padding: 8px;
        }}
        th {{
            background-color: #f2f2f2;
        }}
    </style>
</head>
<body>
{html_content}
</body>
</html>
"""
    return template

def process_single_file(input_path, output_path, title=None):
    """
    Converts a single Markdown file to HTML.

    Parameters:
        input_path (str): Path to the input Markdown file.
        output_path (str): Path to save the output HTML file.
        title (str, optional): Title for the HTML document.
    """
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
    except Exception as e:
        print(f"Error reading {input_path}: {e}")
        return

    html_content = convert_md_to_html(md_content)
    if title is None:
        title = Path(input_path).stem
    full_html = add_html_template(html_content, title=title)

    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(full_html)
        print(f"Converted '{input_path}' to '{output_path}' successfully.")
    except Exception as e:
        print(f"Error writing {output_path}: {e}")

def process_directory(input_dir, output_dir, title_prefix="Document"):
    """
    Converts all Markdown files in a directory to HTML files.

    Parameters:
        input_dir (str): Path to the input directory containing Markdown files.
        output_dir (str): Path to the directory where HTML files will be saved.
        title_prefix (str): Prefix for the titles of HTML documents.
    """
    input_path = Path(input_dir)
    output_path = Path(output_dir)

    if not input_path.is_dir():
        print(f"Input directory '{input_dir}' does not exist.")
        return

    output_path.mkdir(parents=True, exist_ok=True)

    md_files = list(input_path.glob('*.md')) + list(input_path.glob('*.markdown'))

    if not md_files:
        print(f"No Markdown files found in '{input_dir}'.")
        return

    for md_file in md_files:
        title = f"{title_prefix} - {md_file.stem}"
        html_file = output_path / f"{md_file.stem}.html"
        process_single_file(md_file, html_file, title=title)

def main():
    parser = argparse.ArgumentParser(
        description="Convert Markdown files to HTML files."
    )
    subparsers = parser.add_subparsers(dest='command', help='Sub-commands')

    # Sub-parser for single file conversion
    parser_single = subparsers.add_parser('single', help='Convert a single Markdown file to HTML.')
    parser_single.add_argument('input_file', help='Path to the input Markdown file.')
    parser_single.add_argument('output_file', help='Path to the output HTML file.')
    parser_single.add_argument('--title', help='Title for the HTML document.', default=None)

    # Sub-parser for directory conversion
    parser_dir = subparsers.add_parser('batch', help='Convert all Markdown files in a directory to HTML.')
    parser_dir.add_argument('input_dir', help='Path to the input directory containing Markdown files.')
    parser_dir.add_argument('output_dir', help='Path to the output directory for HTML files.')
    parser_dir.add_argument('--title_prefix', help='Prefix for HTML document titles.', default="Document")

    args = parser.parse_args()

    if args.command == 'single':
        process_single_file(args.input_file, args.output_file, title=args.title)
    elif args.command == 'batch':
        process_directory(args.input_dir, args.output_dir, title_prefix=args.title_prefix)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
