# نصيبك من مية النيل

> **سؤال الصفحة:** كل مصري بياخد كام متر مكعب من مية النيل في السنة — وإمتى النصيب نزل تحت حد الفقر المائي؟

**اللايف:** https://shenoudaemad.github.io/nile-share/

الصفحة بتفتح على رقم واحد: **٤٦٩ متر مكعب** للفرد في السنة (٢٠٢٥)، يعني حوالي ١٢٨٥ لتر في اليوم. وتحتيه الجملة اللي بتفسّر الرقم: الرقم الثابت هو توزيع اتفاقية ١٩٥٩ (٥٥.٥ مليار م³) مقسوم على عدد السكان — وده مش اللي كل واحد بياخده فعلاً، ومش قياس لمية اتغيرت. اللي اتغير إن عدد السكان بقى ٤.٤ ضعف.

بعد كده الصفحة بتحسب من نفس البيانات:
- السنة اللي النصيب نزل فيها تحت ١٠٠٠ م³ (حد الفقر المائي): **١٩٨٨**.
- السنة اللي نزل فيها تحت ٥٠٠ م³ (الفقر المائي المطلق): **٢٠٢١**.
- الرقم اليومي بينزل حوالي **٢٢ لتر** على مدى سنة بنمو ١.٧٣٪ — يعني نحو **٠.٠٦ لتر في اليوم الواحد** (مش ٢٢ لتر كل يوم).
- رسم بياني ١٩٦٠ → ٢٠٥٠: الأرقام الفعلية بخط متصل، والإسقاط النموذجي بخط متقطع.
- اختيار سنة الميلاد: نصيبك يوم ما اتولدت مقابل النهاردة.

الصفحة عربي وإنجليزي، زرار واحد بيقلب اللغة والاتجاه. مفيش أي API ولا مفتاح ولا شبكة: البيانات ملف JS جوّه الريبو.

## الصور

![nile-share live page, Arabic](assets/nile-share-live-ar.png)
*الصفحة الحية: ٤٦٩ متر مكعب للفرد في ٢٠٢٥.*

![nile-share birth year, Arabic](assets/nile-share-birth-year-ar.png)
*الأداة شغالة: اختيار سنة الميلاد — سنة ١٩٩٠ كان النصيب ٩٥٠ م³، والنهاردة ٤٦٩ م³.*

![nile-share chart](assets/nile-share-chart.png)
*رسم بياني من نفس أرقام `data.js`: النصيب للفرد ١٩٦٠ → ٢٠٥٠ مع خطي الفقر المائي والإسقاطين.*

*Screenshots of the live page and the birth-year tool, plus a chart drawn from the same `data.js` numbers.*

## طريقة الحساب

```
النصيب (م³/سنة) = 55.5 مليار ÷ عدد السكان
```

- **حصة النيل:** ٥٥.٥ مليار م³ في السنة، حصة مصر المتفق عليها في اتفاقية ١٩٥٩.
- **عدد السكان:** البنك الدولي، مؤشر `SP.POP.TOTL` لمصر، ١٩٦٠–٢٠٢٥، آخر تحديث ١٦ ديسمبر ٢٠٢٦. الرقم في ٢٠٢٥: ١١٨٬٣٦٥٬٩٩٥.
- **حدود ١٠٠٠ و٥٠٠ م³:** مؤشرات فلكنمارك للفقر المائي، وبتتقارن عادةً بموارد المية المتجددة للفرد. هنا بنقارنها بحصة النيل المقسومة على السكان — تقدير تقريبي، مش قياس مباشر للفقر المائي.
- **الإسقاط لـ٢٠٥٠:** مش توقّع رسمي. نسختين: نمو ثابت بمعدل آخر ١٠ سنين (١.٧٣٪ في السنة)، ونسخة أهدى بتبطّأ لـ١٪ في السنة. الناتج ٢٠٥٠ بين ٣٠٥ و٣٣٥ م³ للفرد.

## حدود لازم تتعرف

- الحساب على حصة النيل بس. مش داخل فيه إعادة استخدام مياه الصرف الزراعي، ولا المياه الجوفية، ولا التحلية — ولو دخلوا الرقم يطلع أعلى.
- السكان من البنك الدولي. تقديرات جهاز الإحصاء المحلي أقل شوية (حوالي ١٠٧ مليون)؛ على أرقامه النصيب يطلع حوالي ٥٢٠ م³ وعبور ٥٠٠ يتأخر شهور.
- ده متوسط وطني، والتوزيع الفعلي بين المحافظات والفلاح والمدينة مش متساوي.
- الرقم بيتحدّث لما البنك الدولي ينزّل سنة جديدة؛ الصفحة مش بتعمل حساب للسنة الجارية.
- الرقم مش استهلاك: ده توزيع الاتفاقية على السكان. استهلاك الفرد الفعلي (بيت وزراعة وصناعة) حكاية تانية، والتوزيع بين المحافظات مش متساوي.

## تشغيل محلي

```bash
git clone https://github.com/shenoudaemad/nile-share.git
cd nile-share
python3 -m http.server 8000
# افتح http://localhost:8000
```

أو افتح `index.html` على طول — مفيش build ولا تبعيات.

## التحقق

```bash
python3 verify.py
```

`verify.py` بيقرأ `data.js`، يعيد حساب كل رقم في الصفحة بـ`model.py`، ويتأكد إن الأرقام في `index.html` مطابقة، وإن مفيش أي مورد خارجي، وإن الـREADME فيه اللغتين والحدود.

## الملفات

| ملف | إيه فيه |
| --- | --- |
| `index.html` | الصفحة، عربي/إنجليزي |
| `data.js` | سلسلة السكان ١٩٦٠–٢٠٢٥ (البنك الدولي) |
| `app.js` | الحساب والرسم واللغة |
| `model.py` | نفس الحساب بـPython للتحقق المستقل |
| `verify.py` | ٣٨ فحص |
| `changelog.md` | سجل التغييرات |

---

# Your share of the Nile (English)

> **The question this page answers:** how many cubic metres of Nile water does each Egyptian get a year — and when did that share drop below the water-poverty line?

**Live:** https://shenoudaemad.github.io/nile-share/

The page opens on one number: **469 cubic metres** per person per year (2025), about 1,285 litres a day. Under it sits the sentence that explains it: what is fixed is the 1959 agreement allocation (55.5 billion m³) divided by population — not what each person actually consumes, and not a measured series of water. What changed is the population, now 4.4× larger.

Then it computes, from the same series:
- the year the share fell below 1,000 m³ (water poverty): **1988**;
- the year it fell below 500 m³ (absolute scarcity): **2021**;
- the daily figure falls about **22 litres over a year** at 1.73% growth — about **0.06 litres a day**, not 22 litres a day;
- a 1960 → 2050 chart: actual figures solid, model projection dashed;
- a birth-year picker: the share the year you were born versus today.

Arabic and English, one button swaps language and direction. No API, no key, no network: the data is a JS file in the repo.

## How it is calculated

```
share (m³/yr) = 55.5 billion ÷ population
```

- **Nile share:** 55.5 billion m³ a year, Egypt's allocation under the 1959 agreement.
- **Population:** World Bank `SP.POP.TOTL` for Egypt, 1960–2025, updated 16 December 2026. 2025 figure: 118,365,995.
- **The 1,000 and 500 m³ lines:** the Falkenmark water-scarcity indicators, normally compared against renewable water per person. Here they are compared against the Nile allocation divided by population — an approximation, not a direct measurement of scarcity.
- **The 2050 line:** not an official forecast. Two variants — constant growth at the last ten years' rate (1.73% a year), and a slower one easing to 1% a year. Result for 2050: between 305 and 335 m³ per person.

## Limits

- Only the Nile share is counted. Reused drainage water, groundwater and desalination are excluded; including them raises the figure.
- Population is the World Bank series. Egypt's own statistics agency publishes a lower count (about 107 million); on that basis the share is about 520 m³ and the 500 crossing comes later.
- This is a national average; the real split between governorates, farm and city is not equal.
- The number moves when the World Bank publishes a new year; the page does not estimate the current year.
- This is an allocation, not consumption: it is the agreement share divided by population, not what a person uses at home, on a farm or in a factory.

## Run it locally

```bash
git clone https://github.com/shenoudaemad/nile-share.git
cd nile-share
python3 -m http.server 8000
# open http://localhost:8000
```

Or just open `index.html` — no build, no dependencies.

## Verify

```bash
python3 verify.py
```

`verify.py` reads `data.js`, recomputes every figure with `model.py`, checks the numbers printed in `index.html`, confirms there is no external resource, and that the README carries both languages and the limits.

## License

MIT — see `LICENSE`.
