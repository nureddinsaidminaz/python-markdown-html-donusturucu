# Markdown HTML Dönüştürücü

Python ile yazılmış gelişmiş bir Markdown --> HTML dönüştürücüdür.

Program `metin.md` dosyasını okur, Markdown biçimlendirmelerini HTML etiketlerine çevirir ve sonucu `cikti.html` olarak verir. Oluşan HTML dosyası tarayıcıda bir web sayfası gibi görüntülenebilir.

## Özellikler

- Markdown dosyasını okuma
- HTML dosyası üretme
- Tam HTML sayfa iskeleti oluşturma
- CSS ile basit sayfa tasarımı
- Başlık dönüştürme
 - `#` --> `<h1>`
 - `##` --> `<h2>`
 - `###` --> `<h3>`
- Paragaf dönüştürme
- Sırasız liste desteği
- Sıralı liste desteği
- Kalın yazı desteği
- İtalik yazı desteği
- Link dönüştürme
- Blok alıntı desteği
- Kod bloğu desteği
- Komut satırından giriş/çıkış dosyası belirleme

## Kullanılan Tekonolojiler

- Python
- `argparse`
- `html`
- `re`
- `pathlib`
- `typing`
- Dosya okuma / yazma
- Regex
- Basit parser mantığı
- HTML
- CSS

## Dosyalar

- `maim.py`: Ana dönüştürücü dosya
- `metin.md`: Örnek MD dosyası
- `cikti.html`: Örnek çıktı
- `.gitignore`: Gereksiz dosyalar githubtan uzak olsun diye
- `README.md`: Proje açıklaması

## Çalıştırma
Varsayılan kullanım:

```bash 
python3 main.py
```


