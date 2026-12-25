# سوق الولايات

لعبة تجارة سريعة على خريطة الجزائر. تختار ولاية، تبعث قوافل بسلعتها، تتبع البرّاح، وتوصل قافلة الذهب لدارك قبل ما يحبسوها. الطرح حوالي 5 دقايق.

**الحالة:** نموذج، لاعب واحد ضد الكمبيوتر.

## تشغيل اللعبة

اللعبة صفحة ويب، بلا مكتبات وبلا تثبيت:

```
python3 -m http.server 8000
```

وافتح http://localhost:8000

## تعديل اللعبة

عدل في `src/game.html`، ومن بعد:

```
python3 build.py
```

ما تعدلش في `index.html` مباشرة، على خاطر `build.py` يعاود يكتبو.

| الملف | واش فيه |
|---|---|
| `src/game.html` | الشكل، القواعد، الرسم، والأزرار |
| `src/terrain.js` | رسم صور التضاريس حسب التقريب |
| `src/map.json` | حدود الـ69 ولاية |
| `img/` | التضاريس، القوافل، المدن، والسلع |
| `tools/render/` | البرنامج اللي صنع القوافل والمدن والسلع |

## وين نلقى كل حاجة في `src/game.html`

| تحب تبدل | حوس على |
|---|---|
| المدن والسلع | `CT=[` |
| الهدف وأسعار القوافل والحمولة | `GOAL=`، `CARS=`، `LCOST=` |
| الصعوبة | `LV=[` |
| حساب السومة | `function val` |
| العصابة | `function gangs` |
| الكمبيوتر | `function ai` |

## إعادة صنع القوافل والمدن (اختياري)

يحتاج `gcc` وPython مع `numpy` و`Pillow`:

```
cd tools/render
gcc -O3 -march=native -ffast-math -shared -fPIC render.c -o render.so -lm
python3 render_all.py a && python3 render_all.py b && python3 finish.py
```

## المصادر والحقوق

شوف [ATTRIBUTION.md](ATTRIBUTION.md).
