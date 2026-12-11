# Alimete'ye ragebait doğum günü sayfası

Tek dosyalık (`index.html`) bir doğum günü sürprizi. Önce trolleyip sonra kutluyor:

1. **Hediyeyi aç**: Her şey masum başlıyor.
2. **Sahte yükleme**: Çubuk %99'da takılıyor, sonra "sabırsız kullanıcı tespit edildi" hatası çıkıyor.
3. **Kaçan buton**: "Hediyemi al" butonu 8 kez kaçıyor.
4. **Güvenlik kontrolü**: "Ben robot değilim" kutusu kendi kendine boşalıyor, "12 mi? Emin misin?" diye üç kez soruluyor, sonra "Alimete'nin olduğu tüm kareleri seç" deniyor. Aralarında başka kişiler de var; kedi seçilmeden geçilmiyor.
5. **Pasta**: 12 mum, pastaya dokunarak ya da mikrofona üfleyerek söndürülüyor. Bir mum tekrar yanıyor.
6. **Kutlama**: Konfeti, mesaj, "Arşivimden seçmeler" fotoğraf galerisi ve Spotify'dan gerçek doğum günü şarkıları.

## Kişiselleştirme

`index.html` içindeki `CONFIG` kısmını değiştir:

```js
const CONFIG = {
  name: "Alimete",
  age: 12,
  from: "Seni en çok sinir eden arkadaşın",
  songs: [
    { title: "İyi ki Doğdun · Can Bonomo", uri: "spotify:track:51qhFS6BXk6tTLVlzBVxWF" },
    ...
  ]
};
```

Fotoğraflar `img/` klasöründe, listesi `CONFIG.photos` içinde (`CONFIG.decoys` Alimete olmayan kişiler). Yeni fotoğrafı kare kırpıp `img/` içine koy, adını listeye ekle, sonra fotoğrafları sayfanın içine gömmek için şunu çalıştır:

```
python3 tools/inline_images.py
```

Böylece `index.html` tek başına açıldığında da fotoğraflar görünür.

Başka bir şarkı eklemek için Spotify'da şarkıda **Paylaş → Şarkı bağlantısını kopyala** de. Bağlantıdaki `track/` sonrasındaki kodu `spotify:track:KOD` şeklinde yaz.

## Render'a yükleme

1. [render.com](https://render.com) → **New +** → **Static Site**
2. GitHub deposunu (`Do-um-g-n-`) ve dalı seç
3. **Build Command**: boş bırak · **Publish Directory**: `.`
4. **Deploy**'a bas. Gelen `https://....onrender.com` linkini Alimete'ye gönder.

(Alternatif: Render'da **New + → Blueprint** seçersen `render.yaml` dosyası ayarları kendiliğinden yapar.)
