# 🎂 Alimete'ye ragebait doğum günü sayfası

Tek dosyalık (`index.html`) bir doğum günü sürprizi. Önce trolleyip sonra kutluyor:

1. 🎁 **Hediyeyi aç**: Her şey masum başlıyor.
2. 📦 **Sahte yükleme**: Çubuk %99'da takılıyor, sonra "Sabırsız kullanıcı tespit edildi" hatası çıkıyor.
3. 🏃 **Kaçan buton**: "Hediyemi Al" butonu 8 kez kaçıyor.
4. 🔒 **Güvenlik kontrolü**: "Ben robot değilim" kutusu kendi kendine boşalıyor, sonra "12 mi? Emin misin?" diye üç kez soruluyor.
5. 🎂 **Pasta**: 12 mum dokunarak ya da mikrofona üfleyerek söndürülüyor. Bir mum tekrar yanıyor 😈
6. 🥳 **Kutlama**: Konfeti, "İyi ki doğdun" şarkısı ve mesaj.

## Kişiselleştirme

`index.html` içindeki `CONFIG` kısmını değiştir:

```js
const CONFIG = {
  name: "Alimete",
  age: 12,
  from: "— Seni en çok sinir eden arkadaşın"
};
```

## Render'a yükleme

1. [render.com](https://render.com) → **New +** → **Static Site**
2. GitHub deposunu (`Do-um-g-n-`) seç ve dalı (branch) seç
3. **Build Command**: boş bırak · **Publish Directory**: `.`
4. **Deploy**'a bas. Gelen `https://....onrender.com` linkini Alimete'ye gönder 🎉

(Alternatif: Render'da **New + → Blueprint** seçersen `render.yaml` dosyası ayarları kendiliğinden yapar.)
