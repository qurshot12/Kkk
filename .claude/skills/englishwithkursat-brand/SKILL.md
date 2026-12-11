---
name: englishwithkursat-brand
description: @englishwithkursat marka tasarımı. Kürşat için yapılan her görsel işte kullan: quiz, carousel, story, landing page, ders materyali, web sayfası. Renkler, font, vurgu kuralları, profil bloğu ve CTA kalıbı burada.
---

# @englishwithkursat marka tasarımı

Kürşat'ın İngilizce öğretim içerikleri için görsel kimlik. Sade, beyaz zeminde büyük kalın tipografi, tek renk vurgu (sarı). Süs yok, gradyan yok, gölge yok. Metin tasarımın kendisidir.

Canlı örnek: `reference/carousel-ornek.html` (8 slaytlık onaylanmış carousel). Yeni bir şey tasarlamadan önce bu dosyayı aç ve oku; ölçüleri, boşlukları ve vurgu kullanımını oradan al.

## Renkler

| Rol | Renk | Not |
|---|---|---|
| Ana metin / koyu zemin | `#0A1226` | Siyaha yakın lacivert. Eski `#14264C` artık kullanılmıyor. |
| Vurgu | `#FFD60A` | Sarı. Sadece aşağıdaki vurgu kurallarıyla. |
| Ana zemin | `#FFFFFF` | İç sayfalar her zaman beyaz. |
| İkincil metin (açık zeminde) | `#5B6478` | Kullanıcı adı, etiket, açıklama. |
| Yumuşak metin | `#3A4A66` | "Göndereyim." gibi alt satırlar. |
| Kart zemini (açık) | `#FAF8F3` | Örnek cümle kartları. |
| İkincil metin (koyu zeminde) | `#AEB8CC` | |
| Kart zemini (koyu) | `#17223D` | |
| Onay rozeti | `#1D9BF0` | Sadece isim yanındaki mavi tik. |

Koyu zemin (`#0A1226`) sadece kapakta / giriş ekranında: dikkat çekmek için. Uzun metin okunan her yer beyaz zemin.

## Tipografi

- Font: **Poppins** (400, 500, 600, 700, 800), Google Fonts.
- Başlıklar: `letter-spacing: -0.03em`, `line-height: 1.16–1.2`, `text-wrap: pretty`.
- Gövde: 500 ağırlık; önemli kısım aynı cümle içinde 700/800 kalın.
- Etiketler (ÖRNEK 1, İNGİLİZCESİ gibi): büyük harf, 700, `letter-spacing: 0.08em`, `#5B6478`, küçük punto.
- Carousel (1080×1350) ölçüleri: kapak başlığı 96px, ana cümle 72–88px, paragraf 60–68px, not 40px. Ekran/web için oranı koru, ölçeği küçült.

## Vurgu kuralları (önemli)

- Sarı arka planlı vurgu **az kullanılır**: bir sayfada en fazla bir-iki ifade, ve sadece mesajın kilit cümlesi.
  ```html
  <span style="background:#FFD60A; color:#0A1226; padding:0 8px; border-radius:8px; -webkit-box-decoration-break:clone; box-decoration-break:clone; font-weight:700;">Demek ki sorun kelime değil.</span>
  ```
- Diğer önemli yerler sadece **kalın** yazılır, sarı yapılmaz.
- Koyu zeminde vurgu: sarı **yazı rengi** (`color:#FFD60A; font-weight:800`), kutu yok.
- İngilizce örnek cümle her zaman Türkçesinin **altında**, sol kenarında 12px sarı şerit olan kartta:
  ```html
  <div style="background:#FAF8F3; border-left:12px solid #FFD60A; border-radius:20px; padding:36px 44px;">…</div>
  ```

## Profil bloğu

Her içerik ekranının üstünde: yuvarlak avatar (`assets/kursat-avatar.jpg`, sarı zeminli fotoğraf), yanında **Kürşat** (700) + mavi tik, altında `@englishwithkursat` (400, gri). Kapakta daha büyük. Koyu zeminde avatarın çevresinde 6px sarı halka.

## CTA kalıbı

Son ekran: üstte küçük sarı çizgi + `@englishwithkursat`, ortada teklif cümlesi (anahtar kısım sarı vurgulu), altında:
"Yorumlara **[KELİME]** yaz" — kelime koyu (`#0A1226`) kutu içinde sarı yazıyla — ve altında gri "Göndereyim.". Bu blok en alta yapışmaz, biraz yukarıda durur.

## Yazım tonu

Türkçe, samimi, "sen" diye hitap. Kısa cümleler. Bir ekranda tek fikir. İngilizce örnekler doğal ve günlük.

## Quiz / interaktif ekranlar için

- Soru ekranı beyaz zemin; soru metni büyük ve kalın, üstünde "SORU 1/5" etiketi.
- Seçenekler: tam genişlik, 2px `#0A1226` kenarlıklı, 16px yuvarlak köşeli gerçek `<button>`lar; hover'da `#FAF8F3` zemin.
- Seçili seçenek: sarı zemin (`#FFD60A`), koyu yazı.
- Doğru / yanlış: sadece renge güvenme; ✓ / ✗ ikonu ve "Doğru!" / "Tam değil" yazısı ekle. Doğru için `#15803D`, yanlış için `#B91C1C` kenarlık ve ikon.
- Açıklama, cevaptan sonra İngilizce örnek kartı formatında gösterilir.
- Sonuç ekranı kapak gibi koyu zemin olabilir; ardından CTA kalıbı.
- İlerleme çubuğu: ince, zemin `#E9E5DA`, dolu kısım `#FFD60A`.
- Erişilebilirlik: metin kontrastı en az 4.5:1, ikon-only butonlara `aria-label`.

## Yapma

- Gradyan, gölge, emoji yağmuru, stok ikon setleri, başka vurgu rengi.
- Her şeyi sarı yapmak.
- `#14264C` kullanmak (eski lacivert).
- Uzun metni koyu zeminde vermek.
