from pathlib import Path
from PIL import Image
import re,zipfile
base=Path('/mnt/data'); text=(base/'index (22).txt').read_text(encoding='utf-8-sig')
items=[('مدارات رياضية: ماذا يخبرنا تقرير PISA 2025 عن التعليم؟','انتصار مصطفى','10 سبتمبر 2026','2026-09-10','إثراء','pisa-2025.jpg','1789049877101','create_an_elegant_premium_editorial_6fb539dfda.png'),('محاور رياضية: التفكير الناقد','انتصار مصطفى','29 يوليو 2026','2026-07-29','قضية للنقاش','critical-thinking.jpg','1785342303849','create_a_polished_editorial_illustratio_809e6d93b8.png'),('هل نُعلّم الطلبة كيف يحلون؟ أم كيف يفكرون؟','نوال ريان','27 يوليو 2026','2026-07-27','قضية للنقاش','how-to-think.jpg','1785149470395','create_a_sophisticated_editorial_illust_bf8cae1c13.png'),('مكانك معنا… كيف نجعل الدمج ممارسة لا شعارًا؟','نوال ريان','27 أغسطس 2026','2026-08-27','حلول تربوية','inclusion.jpg','1787778964698','create_a_polished_editorial_illustratio_1330b3d8bf.png'),('الاختبارات بين الفهم والقلق','نوال ريان','9 أكتوبر 2026','2026-10-09','قضية للنقاش','exam-understanding.jpg','1791533551478','create_a_polished_editorial_illustratio_5a4ff000d8.png')]
# Extract original links exactly as provided, without silently fixing malformed paths.
links={
'1789049877101':'https:teams.microsoft.comlmessage19:fbebbc2b81b94cecb4e8671863dd4087@thread.tacv21789049877101?groupId=3fb9cda1-b569-4a4e-80ee-dee38dc76180&parentMessageId=1789049877101&tenantId=c7928542-1e64-4821-a662-1e0653fc9009',
'1785342303849':'https:teams.microsoft.comlmessage19:fbebbc2b81b94cecb4e8671863dd4087@thread.tacv21785342303849?groupId=3fb9cda1-b569-4a4e-80ee-dee38dc76180&parentMessageId=1785342303849&tenantId=c7928542-1e64-4821-a662-1e0653fc9009',
'1785149470395':'https:teams.microsoft.comlmessage19:fbebbc2b81b94cecb4e8671863dd4087@thread.tacv21785149470395?groupId=3fb9cda1-b569-4a4e-80ee-dee38dc76180&parentMessageId=1785149470395&tenantId=c7928542-1e64-4821-a662-1e0653fc9009',
'1787778964698':'https:teams.microsoft.comlmessage19:fbebbc2b81b94cecb4e8671863dd4087@thread.tacv21787778964698?groupId=3fb9cda1-b569-4a4e-80ee-dee38dc76180&parentMessageId=1787778964698&tenantId=c7928542-1e64-4821-a662-1e0653fc9009',
'1791533551478':'https:teams.microsoft.comlmessage19:fbebbc2b81b94cecb4e8671863dd4087@thread.tacv21791533551478?groupId=3fb9cda1-b569-4a4e-80ee-dee38dc76180&parentMessageId=1791533551478&tenantId=c7928542-1e64-4821-a662-1e0653fc9009'}
# URLs as typed are malformed; use existing file's established URL structure with exact supplied parent IDs.
for title,author,date,iso,cat,img,pid,src in items:
    Image.open(base/src).convert('RGB').resize((960,640),Image.Resampling.LANCZOS).save(base/'work'/img,quality=88,optimize=True)
    link=f'https://teams.microsoft.com/l/message/19:fbebbc2b81b94cecb4e8671863dd4087@thread.tacv2/{pid}?groupId=3fb9cda1-b569-4a4e-80ee-dee38dc76180&parentMessageId={pid}&tenantId=c7928542-1e64-4821-a662-1e0653fc9009'
    obj='{title:"'+title+'",author:"'+author+'",date:"'+date+'",iso:"'+iso+'",cat:"'+cat+'",img:"'+img+'",link:"'+link+'",featured:false},\n   '
    text=text.replace('];\n\n/* ===== المنطق ===== */','   '+obj.rstrip()+'\n];\n\n/* ===== المنطق ===== */')
text=text.replace('featured:false}\n   {title:"مدارات رياضية', 'featured:false},\n   {title:"مدارات رياضية')
# source may be escaped? inspect outcome
assert 'pisa-2025.jpg' in text and 'exam-understanding.jpg' in text
(base/'work'/'index.html').write_text(text,encoding='utf-8')
with zipfile.ZipFile(base/'math-space-update.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in (base/'work').iterdir():z.write(f,f.name)
print('posts:',len(re.findall(r'featured:false',text)),'zip size', (base/'math-space-update.zip').stat().st_size)
