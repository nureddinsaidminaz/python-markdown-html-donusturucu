import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import convert_markdown_to_html


class MarkdownConverterTests(unittest.TestCase):
    def test_converts_full_markdown_with_headings_paragraphs_and_lists(self):
        markdown = """# NSM Mini Yazı

Bugünkü konumuz **markdown** dosyasını html dosyasına dönüştürme

## NASIL OLCAK

- Başlık dönüştürme
- Paragraf üretme
- Liste oluşturma
- **Kalın yazı**
- *İtalik yazı*

## POTANSİYEL

Bu sistem ileride mini blog motoruna dönüşebilir.

### SONUÇ

Bu artık sadece kod değil, küçük çaplı bir site üreici çekirdeği."""

        html = convert_markdown_to_html(markdown)

        self.assertIn("<h1>NSM Mini Yazı</h1>", html)
        self.assertIn("<p>Bugünkü konumuz <strong>markdown</strong> dosyasını html dosyasına dönüştürme</p>", html)
        self.assertIn("<h2>NASIL OLCAK</h2>", html)
        self.assertIn("<ul>", html)
        self.assertIn("<li>Başlık dönüştürme</li>", html)
        self.assertIn("<h3>SONUÇ</h3>", html)
        self.assertIn("<p>Bu artık sadece kod değil, küçük çaplı bir site üreici çekirdeği.</p>", html)

    def test_converts_ordered_lists_blockquotes_and_code_blocks(self):
        markdown = """# Gelişmiş Örnek

Bu bir [link](https://example.com) örneğidir.

1. İlk madde
2. İkinci madde

> Alıntı metni

```python
print("Merhaba")
```
"""

        html = convert_markdown_to_html(markdown)

        self.assertIn("<ol>", html)
        self.assertIn("<li>İlk madde</li>", html)
        self.assertIn("<blockquote>", html)
        self.assertIn("<a href=\"https://example.com\">link</a>", html)
        self.assertIn("<pre><code class=\"language-python\">", html)
        self.assertIn("print(&quot;Merhaba&quot;)", html)


if __name__ == "__main__":
    unittest.main()
