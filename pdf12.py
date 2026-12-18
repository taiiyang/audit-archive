import pathlib,re,sys
from fpdf import FPDF
src=pathlib.Path(sys.argv[1]); dst=src.with_suffix(".pdf")
text=src.read_text(encoding="utf-8")
text=re.sub(r'[0-9a-f]{32,}',lambda m:"\n".join(m.group(0)[i:i+32] for i in range(0,len(m.group(0)),32)),text)
pdf=FPDF(format="Letter")
pdf.set_margins(25.4,25.4,25.4); pdf.set_auto_page_break(True,margin=25.4)
pdf.add_font("cjk","","/system/fonts/NotoSansCJK-Regular.ttc",collection_font_number=3)
pdf.add_page(); pdf.set_font("cjk",size=12)
for para in text.split("\n"):
    pdf.set_x(25.4); pdf.multi_cell(165.1,5.08,para if para.strip() else " ",align="L")
pdf.output(str(dst)); print(dst,pdf.pages_count,"pages")
