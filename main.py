import argparse
import html
import re
from pathlib import Path
from typing import List


def satir_ici_markdown_cevir(metin: str) -> str:
    metin = html.escape(metin, quote=True)
    metin = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", metin)
    metin = re.sub(r"\*(.+?)\*", r"<em>\1</em>", metin)
    metin = re.sub(r"\[(.+?)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', metin)
    return metin


def _parse_blockquote(block_lines: List[str]) -> str:
    content = " ".join(line.strip().replace(">", "", 1).strip() for line in block_lines if line.strip())
    return f"<blockquote>{satir_ici_markdown_cevir(content)}</blockquote>"


def _parse_code_block(lines: List[str], language: str = "") -> str:
    code = "\n".join(line.rstrip() for line in lines)
    if language:
        return f'<pre><code class="language-{language}">{html.escape(code)}</code></pre>'
    return f"<pre><code>{html.escape(code)}</code></pre>"


def convert_markdown_to_html(metin: str) -> str:
    satirlar = metin.splitlines()
    html_satirlari: List[str] = []
    index = 0

    while index < len(satirlar):
        satir = satirlar[index]
        temiz_satir = satir.strip()

        if not temiz_satir:
            index += 1
            continue

        if temiz_satir.startswith(">"):
            blok = []
            while index < len(satirlar) and satirlar[index].strip().startswith(">"):
                blok.append(satirlar[index])
                index += 1
            html_satirlari.append(_parse_blockquote(blok))
            continue

        if temiz_satir.startswith("```"):
            language = temiz_satir[3:].strip()
            blok = []
            index += 1
            while index < len(satirlar):
                mevcut_satir = satirlar[index]
                if mevcut_satir.strip().startswith("```"):
                    index += 1
                    break
                blok.append(mevcut_satir)
                index += 1
            html_satirlari.append(_parse_code_block(blok, language))
            continue

        if re.match(r"^\s*-\s+", satir):
            html_satirlari.append("<ul>")
            while index < len(satirlar):
                mevcut_satir = satirlar[index]
                temiz_mevcut = mevcut_satir.strip()

                if not temiz_mevcut:
                    break
                if not re.match(r"^\s*-\s+", mevcut_satir):
                    break

                madde = re.sub(r"^\s*-\s+", "", mevcut_satir).strip()
                html_satirlari.append(f"<li>{satir_ici_markdown_cevir(madde)}</li>")
                index += 1

            html_satirlari.append("</ul>")
            continue

        if re.match(r"^\s*\d+\.\s+", satir):
            html_satirlari.append("<ol>")
            while index < len(satirlar):
                mevcut_satir = satirlar[index]
                temiz_mevcut = mevcut_satir.strip()

                if not temiz_mevcut:
                    break
                if not re.match(r"^\s*\d+\.\s+", mevcut_satir):
                    break

                madde = re.sub(r"^\s*\d+\.\s+", "", mevcut_satir).strip()
                html_satirlari.append(f"<li>{satir_ici_markdown_cevir(madde)}</li>")
                index += 1

            html_satirlari.append("</ol>")
            continue

        if temiz_satir.startswith("###"):
            icerik = satir_ici_markdown_cevir(temiz_satir[3:].strip())
            html_satirlari.append(f"<h3>{icerik}</h3>")
        elif temiz_satir.startswith("##"):
            icerik = satir_ici_markdown_cevir(temiz_satir[2:].strip())
            html_satirlari.append(f"<h2>{icerik}</h2>")
        elif temiz_satir.startswith("#"):
            icerik = satir_ici_markdown_cevir(temiz_satir[1:].strip())
            html_satirlari.append(f"<h1>{icerik}</h1>")
        else:
            paragraflar = []
            while index < len(satirlar):
                mevcut_satir = satirlar[index]
                temiz_mevcut = mevcut_satir.strip()

                if not temiz_mevcut:
                    break
                if temiz_mevcut.startswith("#") or re.match(r"^\s*-\s+", mevcut_satir) or re.match(r"^\s*\d+\.\s+", mevcut_satir):
                    break
                if temiz_mevcut.startswith(">") or temiz_mevcut.startswith("```"):
                    break

                paragraflar.append(temiz_mevcut)
                index += 1

            metin_paragrafi = " ".join(paragraflar)
            if metin_paragrafi:
                html_satirlari.append(f"<p>{satir_ici_markdown_cevir(metin_paragrafi)}</p>")
            continue

        index += 1

    govde = "\n".join(html_satirlari)

    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Markdown HTML Dönüştürücü</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            color: #222;
            padding: 40px;
        }}
        main {{
            max-width: 800px;
            margin: 0 auto;
            background-color: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
        }}
        h1 {{
            font-size: 36px;
            border-bottom: 2px solid #222;
            padding-bottom: 10px;
        }}
        h2 {{
            font-size: 30px;
            color: #333;
        }}
        h3 {{
            color: #555;
        }}
        p {{
            font-size: 18px;
            line-height: 1.6;
        }}
        li {{
            margin-bottom: 8px;
            font-size: 17px;
        }}
        blockquote {{
            border-left: 4px solid #ccc;
            padding-left: 16px;
            color: #555;
            margin: 16px 0;
        }}
        pre {{
            background: #f5f5f5;
            padding: 16px;
            overflow-x: auto;
            border-radius: 8px;
        }}
        code {{
            font-family: Consolas, monospace;
        }}
        strong {{
            color: #000;
        }}
        em {{
            color: #444;
        }}
    </style>
</head>
<body>
    <main>
        {govde}
    </main>
</body>
</html>"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Markdown dosyasını HTML'e dönüştürür")
    parser.add_argument("input", nargs="?", default="metin.md", help="Girdi markdown dosyası")
    parser.add_argument("-o", "--output", default="cikti.html", help="Çıktı HTML dosyası")
    args = parser.parse_args()

    kaynak = Path(args.input)
    hedef = Path(args.output)

    if not kaynak.exists():
        raise FileNotFoundError(f"Girdi dosyası bulunamadı: {kaynak}")

    markdown_metni = kaynak.read_text(encoding="utf-8")
    hedef.write_text(convert_markdown_to_html(markdown_metni), encoding="utf-8")
    print(f"Markdown dosyası başarıyla HTML formatına dönüştürüldü ve '{hedef}' dosyasına kaydedildi.")


if __name__ == "__main__":
    main()
