import json,os,datetime
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Table,TableStyle,Paragraph,Image,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
pdfmetrics.registerFont(TTFont('DV','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
GOLD=colors.HexColor('#B8913A')
d=[x for x in json.load(open(R+'assets/items.json')) if not x['hidden']]
for x in d: x['sold']=x['sold'] or x['stock']==0  # same rule as the website
d=[x for x in d if not x['sold']]+[x for x in d if x['sold']]
today=datetime.date.today().strftime('%d.%m.%Y')
h=ParagraphStyle('h',fontName='DVB',fontSize=17,textColor=GOLD,leading=21)
s=ParagraphStyle('s',fontName='DV',fontSize=9,textColor=colors.grey,leading=12)
m=ParagraphStyle('m',fontName='DVB',fontSize=11,alignment=1)
rows=[['Photo','Model / code','Price (AMD)']]
for x in d:
    p=R+'public/img/%s/semi-sm.jpg'%x['slug']
    if not os.path.exists(p): p=R+'public/img/%s/semi.jpg'%x['slug']
    img=Image(p,width=26*mm,height=32.5*mm) if os.path.exists(p) else ''
    price='Sold out' if x['sold'] else '{:,}'.format(x['price'])
    rows.append([img,Paragraph(x['name'],m),price])
t=Table(rows,colWidths=[45*mm,70*mm,50*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.black),('TEXTCOLOR',(0,0),(-1,0),colors.white),
 ('FONTNAME',(0,0),(-1,0),'DVB'),('FONTNAME',(0,1),(-1,-1),'DV'),('FONTSIZE',(0,0),(-1,-1),10),
 ('ALIGN',(0,0),(-1,-1),'CENTER'),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
 ('LINEBELOW',(0,1),(-1,-1),0.4,colors.HexColor('#dddddd')),('TOPPADDING',(0,1),(-1,-1),3),('BOTTOMPADDING',(0,1),(-1,-1),3)]))
doc=SimpleDocTemplate(R+'assets/magnetix-inventory.pdf',pagesize=A4,topMargin=15*mm,bottomMargin=15*mm,title='Magnetix office chairs price list',author='Magnetix Furniture')
doc.build([Paragraph('MAGNETIX Furniture · Office chairs price list',h),
 Paragraph('Updated %s · Prices in AMD · +374 99 503009 · magnetixfurniture@gmail.com · magnetix.am'%today,s),Spacer(1,6*mm),t])
print(len(d))
