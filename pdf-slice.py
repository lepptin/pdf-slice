#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter


def parse_page_ranges(range_str: str, total_pages: int) -> list[int]:
    """
    '1-10' veya '1-5,8,12-15' gibi 1-tabanlı sayfa ifadelerini
    0-tabanlı sayfa indeks listesine çevirir.
    """
    selected_indices: list[int] = []
    parts = [p.strip() for p in range_str.split(",") if p.strip()]

    if not parts:
        raise ValueError("Geçerli bir sayfa aralığı belirtilmedi.")

    for part in parts:
        if "-" in part:
            bounds = part.split("-")
            if len(bounds) != 2 or not bounds[0].isdigit() or not bounds[1].isdigit():
                raise ValueError(f"Hatalı aralık formatı: '{part}'. Örnek kullanım: 1-10")

            start, end = int(bounds[0]), int(bounds[1])
            if start < 1 or end > total_pages or start > end:
                raise ValueError(
                    f"Sayfa aralığı sınır dışı: '{part}'. Belge toplam {total_pages} sayfa."
                )
            selected_indices.extend(range(start - 1, end))
        else:
            if not part.isdigit():
                raise ValueError(f"Geçersiz sayfa numarası: '{part}'")

            page_num = int(part)
            if page_num < 1 or page_num > total_pages:
                raise ValueError(
                    f"Sayfa numarası sınır dışı: {page_num}. Belge toplam {total_pages} sayfa."
                )
            selected_indices.append(page_num - 1)

    return selected_indices


def split_pdf(input_path: Path, page_range: str, output_path: Path) -> None:
    if not input_path.is_file():
        print(f"Hata: Kaynak dosya bulunamadı -> {input_path}", file=sys.stderr)
        sys.exit(1)

    try:
        reader = PdfReader(str(input_path))
        total_pages = len(reader.pages)
        page_indices = parse_page_ranges(page_range, total_pages)

        writer = PdfWriter()
        for idx in page_indices:
            writer.add_page(reader.pages[idx])

        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("wb") as out_file:
            writer.write(out_file)

        print(
            f"Başarılı: '{input_path.name}' ({total_pages} sayfa) belgesinden "
            f"{len(page_indices)} sayfa dışarı aktarıldı -> {output_path}"
        )

    except ValueError as ve:
        print(f"Parametre Hatası: {ve}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Beklenmeyen Hata: {e}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Büyük PDF dosyalarından belirtilen sayfa aralıklarını ayıklar."
    )
    parser.add_argument(
        "-i", "--input", required=True, type=Path, help="Kaynak PDF dosya yolu"
    )
    parser.add_argument(
        "-p",
        "--pages",
        required=True,
        type=str,
        help="Dışarı aktarılacak sayfalar (Örn: '1-10' veya '1-10,25,30-35')",
    )
    parser.add_argument(
        "-o", "--output", required=True, type=Path, help="Çıktı PDF dosya yolu"
    )

    args = parser.parse_args()
    split_pdf(args.input, args.pages, args.output)


if __name__ == "__main__":
    main()
