import pathlib,re,sys
from PIL import Image,ImageDraw,ImageFont
src=pathlib.Path(sys.argv[1])
text=src.read_text(encoding="utf-8")
text=re.sub(r'[0-9a-f]{32,}',lambda m:"\n".join(m.group(0)[i:i+32] for i in range(0,len(m.group(0)),32)),text)
S=200/25.4
F=ImageFont.truetype('/system/fonts/NotoSansCJK-Regular.ttc',round(12*200/72),index=3)
W,H=round(210*S),round(297*S); M=round(25.4*S); TW=round(159.2*S); LH=round(5.08*S)
pages=[]; im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im); y=M
def nl():
    global im,d,y
    y+=LH
    if y>H-M:
        pages.append(im); im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im); y=M
for para in text.split('\n'):
    line=''
    for ch in para+' ':
        if d.textlength(line+ch,font=F)>TW:
            d.text((M,y),line,font=F,fill='black'); nl(); line=ch.lstrip()
        else: line+=ch
    d.text((M,y),line.rstrip(),font=F,fill='black'); nl()
pages.append(im)
for i,p in enumerate(pages,1):
    out=src.with_name(f"{src.stem}-{i}.jpg"); p.save(out,quality=92); print(out,p.size)
