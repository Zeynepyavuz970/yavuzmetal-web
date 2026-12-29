# Yavuz Metal web sitesi

Hurda kablo alımı ve geri dönüşümü yapan Yavuz Metal'in kurumsal web sitesi.
Canlı adres: [hurdakablom.com](https://hurdakablom.com)

## Özellikler

- **Günlük piyasa verisi:** LME bakır ve alüminyum fiyatları ile TCMB dolar ve euro kuru sunucuda çekilir ve 1 saat önbelleğe alınır. Kaynağa ulaşılamazsa son bilinen değerler gösterilir.
- **İletişim formu:** Fotoğraf eklenebilir ve mesajlar SMTP ile gönderilir. Formda bot koruması, IP başına saatlik gönderim sınırı ve dosya türü denetimi bulunur.
- **SEO:** Sayfalarda schema.org yapısal verisi vardır. Site haritası otomatik üretilir.
- **Güvenlik ve hız:** `.htaccess` içinde Content-Security-Policy ve diğer güvenlik başlıkları, önbellek ve sıkıştırma ayarları yer alır. Görseller WebP biçimindedir.

## Kullanılan teknolojiler

HTML, CSS, JavaScript, PHP 8 ve Python 3. Çerçeve ya da harici paket kullanılmaz.

## Klasör yapısı

| Yol | İçerik |
| --- | --- |
| `site/` | Sunucuya yüklenen dosyalar |
| `site/api/piyasa.php` | LME ve döviz kuru verisi |
| `site/api/iletisim.php` | İletişim formu |
| `araclar/build.py` | HTML sayfalarını, `robots.txt` ve `sitemap.xml` dosyalarını üretir |
| `araclar/urunler.json` | Alınan hurda türlerinin listesi |
| `ornek/smtp-ayar.ornek.php` | SMTP ayar dosyası örneği |

## Yerelde çalıştırma

```bash
python3 araclar/build.py      # sayfaları yeniden üretir
php -S localhost:8000 -t site # siteyi http://localhost:8000 adresinde açar
```

Sayfa metinlerini `site/` içindeki HTML dosyalarında değil, `araclar/build.py` içinde değiştirin. Betik her çalıştığında HTML dosyalarının üzerine yazar.

## Yayına alma

1. `site/` klasörünün içeriğini sunucudaki `public_html` klasörüne yükleyin.
2. `ornek/smtp-ayar.ornek.php` dosyasını `smtp-ayar.php` adıyla `public_html`'in bir üst klasörüne koyup doldurun.
3. `data/` klasörünün PHP tarafından yazılabilir olduğundan emin olun.

## Haklar

Yavuz Metal adı, logosu, fotoğrafları ve videoları işletmeye aittir.
