# فضاء الرياضيات — الواجهة الجديدة

موقع ثابت (HTML + CSS + JavaScript) جاهز للاستضافة على GitHub Pages دون أي إعداد إضافي.

## هيكل الملفات
```
index.html            الصفحة الرئيسية
css/styles.css        نظام التصميم (متغيرات الألوان، RTL، Mobile First)
js/data.js            بيانات المنشورات والتصنيفات ورابط القناة  ← هنا تُعدَّل البيانات
js/app.js             البحث والتصفية والترتيب والإحصائيات والتأثيرات
assets/logos/         شعارا الأونروا وتمكين (مستخرجان كما هما من الموقع الأصلي)
assets/posts/         رسومات المنشورات بصيغة WebP بمقاسين (960 و480)
.nojekyll             لضمان عمل GitHub Pages بلا معالجة Jekyll
```

## النشر على GitHub Pages
1. ارفع محتويات المجلد (وليس المجلد نفسه) إلى جذر المستودع.
2. Settings ← Pages ← Source: Deploy from a branch ← main / root ← Save.

## إضافة رابط منشور مباشر
في `js/data.js` ضع رابط المنشور في الحقل `link`
(من Teams: ⋯ على المنشور ← Copy link). عند تركه فارغًا يُفتح رابط القناة الأصلي.

## إضافة منشور جديد
أضف سطرًا إلى `POSTS` بالحقول نفسها، وضع صورته في `assets/posts/` باسمين:
`اسم.webp` (960×640) و`اسم-480.webp` (480×320).

## تمييز منشور
اجعل `featured: true` ليظهر في قسم «منشور مميز» بدل «أحدث ما نُشر».

## المصادر
Visual in this file was generated with Microsoft Copilot.
(الرسومات التوضيحية للمنشورات مولّدة بواسطة Microsoft Copilot.)
