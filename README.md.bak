# pdf-slice

[English](README.md) | [Türkçe](README.tr.md)

A lightweight, minimal-dependency command-line interface (CLI) tool to quickly extract specific page ranges from large PDF documents into new PDF files.

Designed specifically to slice large technical manuals, books, or reports into smaller chunks that fit within **Large Language Model (LLM)** context windows for translation, summarization, or analysis workflows.

## Features

- **Flexible Page Selection:** Supports single pages (`5`), contiguous ranges (`1-10`), or mixed combinations (`1-4,15,20-35`).
- **High Performance:** Copies only the selected page objects and their referenced resources, processing hundreds of pages in milliseconds.
- **Validation & Bounds Checking:** Catches invalid range syntax or out-of-bounds page numbers before processing.
- **Automatic Directory Creation:** Automatically creates missing parent directories specified in the output path.

## Requirements

- Python 3.9+
- `pypdf`

## Installation

Clone the repository and install the dependency:

```bash
git clone https://github.com/<your-username>/pdf-slice.git
cd pdf-slice
```

Install `pypdf`:

```bash
pip install pypdf
```

*(Alternatively, on Ubuntu/Debian systems: `sudo apt update && sudo apt install -y python3-pypdf`)*

Make the script executable:

```bash
chmod +x pdf_slice.py
```

## Usage

```bash
./pdf_slice.py -i <input.pdf> -p <page_range> -o <output.pdf>
```

### Arguments

| Argument | Short | Required | Description |
| :--- | :---: | :---: | :--- |
| `--input` | `-i` | Yes | Path to the source PDF file |
| `--pages` | `-p` | Yes | Pages to extract (e.g., `1-10` or `1-5,12,20-25`) |
| `--output` | `-o` | Yes | Destination path for the generated PDF file |

### Examples

**1. Extract a specific page range (pages 1 through 10):**
```bash
./pdf_slice.py -i book.pdf -p 1-10 -o part_01_10.pdf
```

**2. Combine the table of contents and first chapter into a single file:**
```bash
./pdf_slice.py -i book.pdf -p 1-4,15-32 -o chapter_01.pdf
```

**3. Save output into a nested directory:**
```bash
./pdf_slice.py -i report.pdf -p 50-75 -o output/sections/financial_analysis.pdf
```

## Error Handling

On invalid input, the tool prints a descriptive message to `stderr` and exits with status code `1`:

- **File not found:** Halts immediately if the source path does not exist.
- **Out-of-bounds pages:** Rejects ranges exceeding the document's total page count (e.g., requesting `990-1005` on a 998-page PDF) and reports the actual page count.
- **Malformed range format:** Rejects non-numeric values or inverted ranges (e.g., `10-5`).

## Contributing

Feel free to open an *Issue* or submit a *Pull Request* for bug reports and feature enhancements.

## License

This project is licensed under the [MIT License](LICENSE).