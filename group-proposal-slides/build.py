from pptx import Presentation
from pptx.util import Inches as I, Pt, Emu
from pptx.dml.color import RGBColor as C
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn

INK=C(0x1F,0x2A,0x37); MUTED=C(0x6B,0x72,0x80); RED=C(0xC0,0x39,0x2B); TEAL=C(0x0F,0x76,0x6E)
GOLD=C(0xD9,0x77,0x06); LIGHT=C(0xF3,0xF4,0xF6); WHITE=C(0xFF,0xFF,0xFF); LINE=C(0xD1,0xD5,0xDB)
RED_L=C(0xFB,0xE9,0xE7); TEAL_L=C(0xE0,0xF2,0xF1); GOLD_L=C(0xFE,0xF3,0xC7)
FONT="Liberation Sans"
prs=Presentation(); prs.slide_width=I(13.333); prs.slide_height=I(7.5)
BLANK=prs.slide_layouts[6]
W,H=13.333,7.5

def slide(bg=WHITE):
    s=prs.slides.add_slide(BLANK)
    s.background.fill.solid(); s.background.fill.fore_color.rgb=bg
    return s

def rect(s,x,y,w,h,fill=None,line=None,shape=MSO_SHAPE.RECTANGLE,lw=1):
    sh=s.shapes.add_shape(shape,I(x),I(y),I(w),I(h))
    sh.shadow.inherit=False
    if fill is None: sh.fill.background()
    else: sh.fill.solid(); sh.fill.fore_color.rgb=fill
    if line is None: sh.line.fill.background()
    else: sh.line.color.rgb=line; sh.line.width=Pt(lw)
    sh.text_frame.text=""
    return sh

def txt(s,x,y,w,h,text,size=18,color=INK,bold=False,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,italic=False,spacing=1.0):
    tb=s.shapes.add_textbox(I(x),I(y),I(w),I(h)); tf=tb.text_frame
    tf.word_wrap=True; tf.vertical_anchor=anchor
    tf.margin_left=tf.margin_right=I(0.05); tf.margin_top=tf.margin_bottom=I(0.02)
    lines=text if isinstance(text,list) else [text]
    for i,l in enumerate(lines):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment=align; p.line_spacing=spacing
        runs=l if isinstance(l,list) else [(l,{})]
        for t,o in runs:
            r=p.add_run(); r.text=t; f=r.font
            f.name=FONT; f.size=Pt(o.get("size",size)); f.bold=o.get("bold",bold)
            f.italic=o.get("italic",italic); f.color.rgb=o.get("color",color)
    return tb

def shape_text(sh,text,size=16,color=INK,bold=False,align=PP_ALIGN.CENTER):
    tf=sh.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    lines=text if isinstance(text,list) else [text]
    for i,l in enumerate(lines):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.alignment=align
        runs=l if isinstance(l,list) else [(l,{})]
        for t,o in runs:
            r=p.add_run(); r.text=t; r.font.name=FONT; r.font.size=Pt(o.get("size",size))
            r.font.bold=o.get("bold",bold); r.font.color.rgb=o.get("color",color)

def header(s,kicker,title,num,speaker):
    txt(s,0.6,0.35,10,0.35,kicker.upper(),12,RED,True)
    txt(s,0.6,0.68,12.1,0.9,title,30,INK,True)
    txt(s,0.6,7.08,8,0.3,f"{speaker}  ·  Hiring People You Know",10,MUTED)
    txt(s,11.8,7.08,0.95,0.3,str(num),10,MUTED,align=PP_ALIGN.RIGHT)

def notes(s,text):
    s.notes_slide.notes_text_frame.text=text

def arrow(s,x1,y1,x2,y2,color=MUTED,w=2):
    c=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,I(x1),I(y1),I(x2),I(y2))
    c.line.color.rgb=color; c.line.width=Pt(w)
    ln=c.line._get_or_add_ln(); e=ln.makeelement(qn('a:tailEnd'),{'type':'triangle','w':'med','len':'med'}); ln.append(e)
    return c

def person(s,cx,cy,color,r=0.22):
    rect(s,cx-r,cy-r-0.12,2*r,2*r,color,shape=MSO_SHAPE.OVAL)
    rect(s,cx-r*1.6,cy+r-0.08,3.2*r,r*1.5,color,shape=MSO_SHAPE.ROUNDED_RECTANGLE)

# ---------- 1 Title
s=slide(INK)
rect(s,0,0,0.25,H,RED)
txt(s,0.9,1.5,11.5,1.2,"Hiring People You Know",48,WHITE,True)
txt(s,0.9,2.75,11.5,0.6,"Affiliation-Based Hiring, Guanxi and Startup Performance in China",22,C(0xF3,0xC9,0xC4))
# network visual
for (x,y) in [(9.6,5.0),(10.6,4.4),(11.6,5.1),(10.4,5.9),(11.5,6.2)]:
    pass
person(s,10.2,5.3,RED,0.28); 
for cx,cy in [(11.4,4.6),(12.1,5.6),(11.2,6.3)]:
    arrow(s,10.2,5.3,cx,cy,C(0x9C,0xA3,0xAF),1.5); person(s,cx,cy,C(0x9C,0xA3,0xAF),0.2)
txt(s,0.9,4.3,8,0.4,"Research Proposal · Research Methods in Management",16,C(0xD1,0xD5,0xDB))
txt(s,0.9,5.4,8.5,1.2,["Jade (n°2693577) · Illiès (n°2693488) · Agathe (n°2693227) · Lina (n°2693695)","Antoine (n°2693228) · Ines (n°2693226) · Chet (n°2693117) · Nini (n°2693477)"],13,C(0xD1,0xD5,0xDB))
txt(s,0.9,6.6,6,0.4,"December 22, 2026",13,C(0x9C,0xA3,0xAF))
notes(s,"Ines: title slide.")

# ---------- 2 Roadmap
s=slide(); header(s,"Overview","What we will show you",2,"Ines")
steps=[("1","Why this topic","Ines"),("2","What we know","Chet"),("3","The gap","Lina"),("4","Hypotheses","Jade"),("5","Research design","Nini"),("6","Measures & analysis","Illiès & Agathe"),("7","Contributions & limits","Antoine")]
for i,(n,t,who) in enumerate(steps):
    x=0.6+i*1.78
    rect(s,x,2.6,1.55,2.2,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    txt(s,x,2.75,1.55,0.7,n,30,RED,True,PP_ALIGN.CENTER)
    txt(s,x+0.08,3.5,1.4,0.8,t,14,INK,True,PP_ALIGN.CENTER)
    txt(s,x+0.08,4.3,1.4,0.4,who,11,MUTED,align=PP_ALIGN.CENTER)
    if i<6: arrow(s,x+1.55,3.7,x+1.78,3.7,LINE,1.5)
txt(s,0.6,5.4,12,0.5,"One question: does hiring people you know help Chinese startups, and does guanxi quality change the answer?",16,INK,italic=True)
notes(s,"Ines: summary slide. Walk the audience through the seven parts.")

# ---------- 3 Why
s=slide(); header(s,"Why this topic","Hiring close former coworkers pays off in Denmark",3,"Ines")
txt(s,0.6,1.75,7,0.4,"Rocha & Brymer (2025, SMJ) · 8,312 Danish startups",14,MUTED)
# diverging bars
base=4.3; scale=0.36
bars=[("Profits","+4–5%",4.5,TEAL),("Sales","+4–5%",4.5,TEAL),("Exit rate","−25%",-5.0,TEAL)]
txt(s,0.6,2.3,6,0.4,"Hiring close former coworkers",16,INK,True)
txt(s,0.6,2.72,6,0.3,"Change compared with firms that did not hire this way",11,MUTED,italic=True)
base=4.55; scale=0.27
bars=[("Profits","+4–5%",4.5),("Sales","+4–5%",4.5),("Exit rate","−25%",-5.0)]
for i,(lab,val,v) in enumerate(bars):
    x=1.0+i*1.6
    if v>0:
        rect(s,x,base-v*scale,0.95,v*scale,TEAL); txt(s,x-0.25,base-v*scale-0.38,1.45,0.35,val,15,TEAL,True,PP_ALIGN.CENTER)
        txt(s,x-0.3,base+0.08,1.55,0.35,lab,13,INK,align=PP_ALIGN.CENTER)
    else:
        rect(s,x,base,0.95,-v*scale,TEAL); txt(s,x-0.25,base-v*scale+0.05,1.45,0.35,val,15,TEAL,True,PP_ALIGN.CENTER)
        txt(s,x-0.3,base-v*scale+0.4,1.55,0.35,lab,13,INK,align=PP_ALIGN.CENTER)
rect(s,0.8,base,4.9,0.02,INK)
# right side
rect(s,6.6,2.2,6.1,1.5,RED_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,6.85,2.35,5.7,0.4,"But not every tie helps",16,RED,True)
txt(s,6.85,2.8,5.7,0.8,"Hiring childhood schoolmates: −3.8% profits, −3.9% sales",15,INK)
rect(s,6.6,3.9,6.1,1.2,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,6.85,4.0,5.7,1.0,"The Danish records show who shares a past. They cannot show the quality of the relationship.",15,INK)
rect(s,6.6,5.3,6.1,1.3,GOLD_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,6.85,5.4,5.7,0.4,"Why China?",16,GOLD,True)
txt(s,6.85,5.85,5.7,0.7,"Guanxi is central in Chinese business. It could make this effect stronger or weaker.",15,INK)
notes(s,"Ines: Startups struggle to hire, so founders often hire former coworkers or schoolmates. Rocha & Brymer: 8,312 Danish startups; hiring close former coworkers linked to +4–5% profits and sales and −25% exits, but childhood schoolmates hurt. Their data could not observe relationship quality and only covered Denmark. In China, guanxi could make the effect stronger or weaker.")

# ---------- 4 RQ
s=slide(INK)
txt(s,0.9,1.2,11,0.4,"RESEARCH QUESTION",13,C(0xF3,0xC9,0xC4),True)
txt(s,0.9,2.0,11.5,3.2,"To what extent is affiliation-based hiring associated with startup performance in China, and how is this relationship moderated by the quality of the underlying guanxi relationships?",34,WHITE,True,spacing=1.1)
txt(s,0.9,6.6,11,0.4,"Chet will now tell you what we already know.",14,C(0x9C,0xA3,0xAF),italic=True)
notes(s,"Ines: read the research question, then hand over to Chet.")

# ---------- 5 What we know
s=slide(); header(s,"What we know","Two research areas, studied separately",5,"Chet")
rect(s,0.6,1.9,5.9,4.3,TEAL_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,0.9,2.05,5.4,0.45,"Hiring people you know",18,TEAL,True)
for i,t in enumerate(["Friends with the right skills make strong teams (Lazar et al., 2022)","Too many friends make the team too similar (Brymer & Rocha, 2024)","Close ex-colleagues help most at the start (Rocha & Brymer, 2025)"]):
    txt(s,0.9,2.7+i*1.1,5.3,1.0,"• "+t,15,INK)
rect(s,6.85,1.9,5.9,4.3,RED_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,7.15,2.05,5.4,0.45,"Guanxi in Chinese hiring",18,RED,True)
for i,t in enumerate(["Guanxi helps small firms find and attract good workers (Ko & Liu, 2017)","Favouring connections feels unfair and lowers trust (Chen et al., 2004)"]):
    txt(s,7.15,2.7+i*1.1,5.3,1.0,"• "+t,15,INK)
txt(s,0.6,6.35,12.1,0.5,"So far, no study links these two areas.",18,INK,True,PP_ALIGN.CENTER)
notes(s,"Chet: Thanks, Ines. So, what do we already know? The research comes from two areas. First, startups that hire people they know. Friends with the right skills make strong teams. But hiring too many friends makes the team too similar. And our core paper shows that close ex-colleagues help most at the start. Second, guanxi in Chinese hiring. Guanxi helps small firms find and attract good workers. But when managers favour their connections, employees find it unfair and trust them less. So far, nobody has linked these two areas.")

# ---------- 6 Five papers
s=slide(); header(s,"Shared literature","Our five shared papers",6,"Chet")
papers=[("Rocha & Brymer (2025)","SMJ · core paper","Hiring people you know can help young firms, depending on the type of tie",RED),
("Ko & Liu (2017)","IJHRM","Small Chinese firms recruit through guanxi, with benefits and risks",RED),
("Chen, Chen & Xin (2004)","Organization Science","Favouring personal ties in HR decisions lowers trust in managers",RED),
("Lazar et al. (2022)","AMJ","Friendship plus complementary skills makes stronger founding teams",TEAL),
("Brymer & Rocha (2024)","Personnel Psychology","Hiring through ties makes the workforce less diverse over time",TEAL)]
for i,(a,j,t,col) in enumerate(papers):
    x=0.6+i*2.47
    rect(s,x,2.0,2.3,4.2,WHITE,LINE,MSO_SHAPE.ROUNDED_RECTANGLE)
    rect(s,x,2.0,2.3,0.12,col)
    txt(s,x+0.15,2.3,2.0,0.9,a,15,INK,True)
    txt(s,x+0.15,3.15,2.0,0.4,j,11,MUTED,italic=True)
    txt(s,x+0.15,3.7,2.0,2.3,t,14,INK)
notes(s,"Chet: Here are the five papers our whole group uses. Rocha and Brymer is our core paper: hiring people you know can help young firms, depending on the type of tie. Ko and Liu show that small Chinese firms already recruit through guanxi, with benefits and risks. Chen, Chen and Xin show that favouritism lowers trust in managers. Lazar and colleagues show that friendship plus the right skills makes strong teams. And Brymer and Rocha show that hiring through ties reduces diversity. Lina will now explain what is missing.")

# ---------- 7 Gap
s=slide(); header(s,"Research gap","Two streams that have never met",7,"Lina")
rect(s,0.6,2.0,4.6,2.6,TEAL_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,0.85,2.15,4.2,0.4,"Affiliation-based hiring",17,TEAL,True)
txt(s,0.85,2.65,4.2,1.8,["Rocha & Brymer (2025)","Employment and education ties","Linked to young firm performance"],14,INK)
rect(s,0.6,4.8,4.6,1.9,RED_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,0.85,4.9,4.2,0.4,"Guanxi in China",17,RED,True)
txt(s,0.85,5.35,4.2,1.3,["Ko & Liu (2017) · Chen et al. (2004)","Recruitment, trust, HR decisions"],14,INK)
arrow(s,5.3,3.3,7.2,4.0,TEAL,2.5); arrow(s,5.3,5.6,7.2,4.6,RED,2.5)
rect(s,7.3,2.9,5.4,2.6,INK,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,7.55,3.05,5.0,0.4,"THE GAP",13,C(0xF3,0xC9,0xC4),True)
txt(s,7.55,3.5,5.0,1.9,"How does the quality of the personal relationship influence the performance benefits of affiliation-based hiring?",19,WHITE,True)
txt(s,0.6,6.75,12,0.3,"",10)
notes(s,"Lina: Existing research has examined affiliation-based hiring and guanxi separately. Rocha & Brymer link ties to performance. Ko & Liu and Chen et al. study guanxi in recruitment and HR, but not the performance effect of relationship quality. Our study brings the two perspectives together.")

# ---------- 8 Guanxi quality
s=slide(); header(s,"Why guanxi quality matters","The same affiliation can hide very different relationships",8,"Lina")
rect(s,0.6,1.9,5.9,4.0,TEAL_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,0.9,2.05,5.3,0.45,"High-quality guanxi",18,TEAL,True)
person(s,1.6,3.1,TEAL); person(s,3.0,3.1,TEAL); arrow(s,1.95,3.05,2.65,3.05,TEAL,3); arrow(s,2.65,3.2,1.95,3.2,TEAL,3)
txt(s,3.6,2.75,2.8,0.8,"Founder and former colleague",14,INK,True)
txt(s,0.9,3.9,5.3,1.9,["• Established trust","• Reliable information","• Strong communication","• Easier cooperation"],15,INK)
rect(s,6.85,1.9,5.9,4.0,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,7.15,2.05,5.3,0.45,"Low-quality guanxi",18,MUTED,True)
person(s,7.85,3.1,MUTED); person(s,9.25,3.1,MUTED)
ln=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,I(8.2),I(3.1),I(8.9),I(3.1)); ln.line.color.rgb=MUTED; ln.line.width=Pt(1.5); ln.line.dash_style=4
txt(s,9.85,2.75,2.8,0.8,"Founder and former university contact",14,INK,True)
txt(s,7.15,3.9,5.3,1.9,["• Little personal interaction","• Less established trust","• Limited knowledge of the person","• Less certainty about cooperation"],15,INK)
txt(s,0.6,6.1,12.1,0.8,"A shared affiliation provides the connection. The quality of the relationship may decide how valuable it is.",17,INK,True,PP_ALIGN.CENTER)
notes(s,"Lina: Guanxi means personal relationships with trust, obligations and exchange. A founder may hire a former colleague they worked with for years, or someone from the same university they barely know. Both are affiliation-based hiring, but the relationships differ. We measure guanxi quality with trust, reciprocity, reliability and information sharing.")

# ---------- 9 Theory
s=slide(); header(s,"Theory","Why ties can help startups",9,"Jade")
items=[("Less uncertainty","Founders know the person's skills and behaviour"),("More trust","Easier to rely on each other under pressure"),("Better coordination","Shared history makes teamwork smoother")]
for i,(t,d) in enumerate(items):
    x=0.6+i*4.15
    rect(s,x,2.1,3.9,2.3,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    txt(s,x+0.25,2.3,3.4,0.5,t,18,TEAL,True)
    txt(s,x+0.25,2.9,3.4,1.3,d,15,INK)
txt(s,0.6,4.8,12.1,0.9,"These benefits matter most for startups, which have limited resources.",17,INK,align=PP_ALIGN.CENTER)
txt(s,0.6,5.7,12.1,1.0,"In China, guanxi can help recruitment (Ko & Liu, 2017), but favouring connections can also hurt fairness and trust (Chen et al., 2004). So the benefit may depend on the quality of the relationship.",15,MUTED,align=PP_ALIGN.CENTER)
notes(s,"Jade: Building on this research gap, our theoretical framework combines insights from affiliation-based hiring and guanxi research. Existing relationships can reduce uncertainty, facilitate trust and improve coordination, which is particularly valuable for startups with limited resources. In the Chinese context, Ko and Liu show that guanxi can facilitate recruitment and candidate assessment. However, Chen and colleagues highlight that favoring personal connections can also undermine fairness and trust. Therefore, the benefits of affiliation-based hiring may depend on both the nature and the quality of the underlying relationships.")

# ---------- 10 H1-H3
s=slide(); header(s,"Hypotheses","We replicate Rocha & Brymer in China",10,"Jade")
rows=[("H1","Affiliation-based hiring → better startup performance","+"),
("H2","Employment ties: close (proximal) ties help more than distant ones","close > distant"),
("H3","Education ties: distant ties help more than close ones","distant > close")]
for i,(h,t,tag) in enumerate(rows):
    y=2.0+i*1.5
    rect(s,0.6,y,12.1,1.3,WHITE,LINE,MSO_SHAPE.ROUNDED_RECTANGLE)
    rect(s,0.6,y,1.3,1.3,TEAL,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    txt(s,0.6,y+0.35,1.3,0.6,h,24,WHITE,True,PP_ALIGN.CENTER)
    txt(s,2.15,y+0.38,7.6,0.6,t,17,INK)
    txt(s,9.9,y+0.38,2.6,0.6,tag,16,TEAL,True,PP_ALIGN.RIGHT)
notes(s,"Jade: Based on Rocha and Brymer's research, we first propose three replication hypotheses. H1 predicts a positive relationship between affiliation-based hiring and startup performance. H2 suggests that proximal employment ties are more beneficial than distal ones, because founders have better knowledge of their former colleagues' professional abilities. In contrast, H3 predicts that distal educational ties are more beneficial than proximal ones, as they may provide access to complementary skills while maintaining the benefits of a shared affiliation.")

# ---------- 11 H4 model
s=slide(); header(s,"Hypotheses","H4: guanxi quality strengthens the link",11,"Jade")
rect(s,0.8,3.2,3.6,1.3,TEAL,shape=MSO_SHAPE.ROUNDED_RECTANGLE); shape_text(s.shapes[-1],"Affiliation-based hiring",17,WHITE,True)
rect(s,8.9,3.2,3.6,1.3,TEAL,shape=MSO_SHAPE.ROUNDED_RECTANGLE); shape_text(s.shapes[-1],"Startup performance",17,WHITE,True)
arrow(s,4.4,3.85,8.9,3.85,INK,2.5); txt(s,4.5,3.95,1.4,0.4,"H1 (+)",15,INK,True,PP_ALIGN.LEFT)
rect(s,4.85,1.9,3.6,1.1,RED,shape=MSO_SHAPE.ROUNDED_RECTANGLE); shape_text(s.shapes[-1],"Guanxi quality",17,WHITE,True)
arrow(s,6.65,3.0,6.65,3.8,RED,2.5); txt(s,6.8,3.25,1.5,0.4,"H4 (+)",15,RED,True)
txt(s,0.8,5.2,11.7,1.2,"High-quality guanxi means mutual trust, reciprocity and reliable information sharing. We predict the positive link is stronger when guanxi quality is high.",17,INK,align=PP_ALIGN.CENTER)
notes(s,"Jade: Our main theoretical extension introduces guanxi quality as a moderating variable. High-quality guanxi, characterized by mutual trust, reciprocity and reliable information sharing, may help startups benefit more from their existing relationships. Therefore, H4 predicts that guanxi quality strengthens the positive relationship between affiliation-based hiring and startup performance.")

# ---------- 12 Contribution
s=slide(); header(s,"Contribution","We ask why some ties help more than others",12,"Jade")
txt(s,0.9,2.4,11.5,2.0,"We connect two research streams and move from recruitment practices to firm performance.",30,INK,True,spacing=1.1)
txt(s,0.9,4.6,11.5,1.0,"Goal: understand why affiliation-based hiring helps some Chinese startups more than others.",18,MUTED)
txt(s,0.9,6.2,11.5,0.5,"Nini will now explain our research design.",15,RED,italic=True)
notes(s,"Jade: Ultimately, our contribution is to connect two existing research streams and move beyond recruitment practices to examine firm-level performance. We aim to understand why affiliation-based hiring may be more beneficial for some Chinese startups than for others. To test these hypotheses, Nini will now explain our research design.")

# ---------- 13 Rocha design
s=slide(); header(s,"Research design","We start from Rocha & Brymer's design",13,"Nini")
stats=[("8,312","Danish startups"),("2001–2012","followed over time"),("Register","linked company–employee data")]
for i,(a,b) in enumerate(stats):
    x=0.6+i*4.15
    rect(s,x,2.0,3.9,1.6,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    txt(s,x,2.15,3.9,0.8,a,30,TEAL,True,PP_ALIGN.CENTER); txt(s,x,2.95,3.9,0.5,b,14,INK,align=PP_ALIGN.CENTER)
txt(s,0.6,4.0,12,0.4,"What we keep",16,INK,True)
keeps=["Two tie types: former colleagues and former schoolmates","Same outcomes: profits, sales, survival","Firm level: share of hires from the founder's past"]
for i,k in enumerate(keeps):
    x=0.6+i*4.15
    rect(s,x,4.5,3.9,1.5,TEAL_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    txt(s,x+0.2,4.65,3.5,1.2,"✓  "+k,15,INK)
notes(s,"Nini: Thank you, Jade. Our research design starts from Rocha and Brymer. They used Danish government records that link companies and employees, covering about 8,000 startups over ten years. They split hiring ties into two types: former colleagues and former schoolmates. We keep the same split, because their results show the two types do not work the same way. We also keep their outcomes (profits, sales and survival) so our results can be compared directly with theirs. Like them, we study the firm: we look at the share of a firm's hires who come from the founder's past.")

# ---------- 14 Why survey
s=slide(); header(s,"Research design","Records show the tie, not the relationship",14,"Nini")
rect(s,0.6,2.0,5.6,3.6,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,0.9,2.15,5.0,0.45,"What records show",18,MUTED,True)
txt(s,0.9,2.8,5.0,2.5,["✓  Same past workplace","✓  Same school","✗  Trust","✗  Strength of the relationship"],18,INK,spacing=1.2)
arrow(s,6.4,3.8,7.3,3.8,INK,2.5)
rect(s,7.5,2.0,5.2,3.6,RED_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,7.8,2.15,4.7,0.45,"So we ask founders",18,RED,True)
txt(s,7.8,2.8,4.7,2.5,"A survey with founders is the only way to measure guanxi quality.",18,INK)
txt(s,0.6,6.0,12.1,0.6,"A survey shows associations, not proof of cause.",16,INK,True,PP_ALIGN.CENTER)
notes(s,"Nini: But we cannot simply copy their data. Government records show that a founder and a new hire share a past workplace or school. They do not show why the founder hired that person: because they trust them, or because the relationship is strong. In China, that difference is exactly what guanxi is about, and it cannot be seen in any record. So we have to ask founders directly, with a survey. One honest point: a survey shows links between variables, not proof of cause, so we will talk about associations, not effects.")

# ---------- 15 Sample
s=slide(); header(s,"Sample","From all young Chinese firms to 300 answers",15,"Nini")
funnel=[("Population","Young Chinese firms: ≤ 8 years, 3–100 employees, ≥ 2 hires",11.0,TEAL),
("Sampling frame","Qichacha company register",9.0,TEAL),
("Stratified random sample","5 cities × same industries as the Danish study",7.0,TEAL),
("Invited","1,500 founders",5.0,GOLD),
("Expected answers","about 300 (≈ 20%)",3.4,RED)]
y=1.9
for i,(a,b,w,col) in enumerate(funnel):
    x=(W-w)/2
    rect(s,x,y,w,0.82,col,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    txt(s,x,y+0.05,w,0.38,a,15,WHITE,True,PP_ALIGN.CENTER)
    txt(s,x,y+0.42,w,0.35,b,12,WHITE,align=PP_ALIGN.CENTER)
    y+=0.95
txt(s,0.6,6.7,12.1,0.35,"Cities: Shanghai · Beijing · Shenzhen · Hangzhou · Chengdu. We do not ask people we know.",13,MUTED,align=PP_ALIGN.CENTER)
notes(s,"Nini: So who would we ask? Our population is young Chinese firms: eight years old or less, with 3 to 100 employees and at least two hires. Our sampling frame is the Qichacha company register, which lists registered Chinese companies. From it we draw a stratified random sample by city and industry. We use five cities (Shanghai, Beijing, Shenzhen, Hangzhou and Chengdu) so our results are not based on one city only, and the same industries as the Danish study. We do not ask people we know, because that would bias the sample. We invite 1,500 founders and expect about 300 answers. That is enough to test the guanxi interaction in H4, which needs a larger sample than a simple link.")

# ---------- 16 Data collection
s=slide(); header(s,"Data collection","Two waves, twelve months apart",16,"Nini")
rect(s,1.0,3.0,11.3,0.06,LINE)
for x,t,d,col in [(2.6,"Wave 1 · now","Hiring ties and guanxi quality",TEAL),(10.6,"Wave 2 · +12 months","Profits, sales, survival",RED)]:
    rect(s,x-0.22,2.82,0.44,0.44,col,shape=MSO_SHAPE.OVAL)
    txt(s,x-2.0,2.1,4.0,0.5,t,17,col,True,PP_ALIGN.CENTER)
    txt(s,x-2.0,3.4,4.0,0.5,d,14,INK,align=PP_ALIGN.CENTER)
cards=[("Language","Chinese survey, translated and back-translated, pilot with 20 founders"),("Common method bias","Two waves, and survival checked in the register"),("Memory","Founders describe hires from the last two years only"),("Nonresponse","Reminders; compare respondents with the register")]
for i,(a,b) in enumerate(cards):
    x=0.6+i*3.1
    rect(s,x,4.4,2.9,2.0,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    txt(s,x+0.2,4.5,2.5,0.4,a,14,INK,True); txt(s,x+0.2,4.95,2.5,1.4,b,12,INK)
notes(s,"Nini: Now, how we collect the data. We would run an online survey in Chinese. The English scales are translated and back-translated to check the meaning, and we pilot the survey with 20 founders to fix unclear questions. Because the founder answers most questions, there is a risk of common method bias. We reduce it in two ways. First, two waves, twelve months apart: hiring and guanxi now, performance later. Second, survival is also checked in the company register. Founders only describe hires from the last two years, to limit memory errors. To check nonresponse, we send reminders and compare respondents with the register on firm age, size and industry. Participation is anonymous and voluntary. Illiès will now show you our exact questions.")

# ---------- 17 Model
s=slide(); header(s,"Measures","Our model has four elements",17,"Illiès & Agathe")
els=[("1","Affiliation-based hiring rate","share of hires"),("2","Type of tie","close or distant, work or school"),("3","Guanxi quality","moderator"),("4","Startup performance","profits, sales, survival")]
for i,(n,a,b) in enumerate(els):
    x=0.6+i*3.1
    rect(s,x,2.1,2.9,2.2,WHITE,LINE,MSO_SHAPE.ROUNDED_RECTANGLE)
    txt(s,x+0.2,2.2,2.5,0.6,n,26,RED,True); txt(s,x+0.2,2.85,2.5,0.8,a,15,INK,True); txt(s,x+0.2,3.6,2.5,0.5,b,12,MUTED)
txt(s,0.6,4.7,12,0.4,"Control variables",16,INK,True)
for i,c in enumerate(["Firm age","Size","Industry","City","Founder experience"]):
    x=0.6+i*2.47
    rect(s,x,5.2,2.3,0.7,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE); shape_text(s.shapes[-1],c,14,INK)
txt(s,0.6,6.15,12.1,0.5,"Performance depends on many factors, not only hiring.",14,MUTED,align=PP_ALIGN.CENTER)
notes(s,"Illiès: Now Agathe and I will show you what we would actually ask the founders. Our model has four elements: the share of affiliation-based hires, the type of tie behind each hire, guanxi quality, and startup performance.\nAgathe: We would also collect control variables: firm age, size, industry, city and founder experience. We include them because performance depends on many factors, not only hiring. For example, an older startup may perform better simply because it has more experience.")

# ---------- 18 H1 measure
s=slide(); header(s,"Measures · H1","Affiliation-based hiring rate",18,"Illiès & Agathe")
for i in range(20):
    x=0.8+(i%10)*0.5; y=2.4+(i//10)*0.75
    person(s,x+0.2,y+0.25,TEAL if i<12 else LINE,0.14)
txt(s,0.8,4.1,5.2,1.2,"12 of 20 hires shared a workplace or school with the founder",15,INK)
txt(s,0.8,5.2,5.2,1.0,"= 60%",44,TEAL,True)
rect(s,6.8,2.2,5.9,4.0,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,7.05,2.4,5.4,0.4,"Questions to the founder",16,INK,True)
txt(s,7.05,2.95,5.4,1.4,["• How many people did you hire in the past two years?","• How many shared a previous workplace or school with you?"],14,INK)
txt(s,7.05,4.5,5.4,0.4,"Test",16,INK,True)
txt(s,7.05,5.0,5.4,1.0,"Multiple regression with controls. H1 is supported if the link is positive and significant.",14,INK)
notes(s,"Illiès: We would ask each founder how many people they hired in the past two years, and how many shared a previous workplace or school with them. If a startup hired 20 people and 12 shared an affiliation with the founder, its affiliation-based hiring rate would be 60%.\nAgathe: To test H1, we would use multiple regression with this rate as the main predictor and performance as the outcome, controlling for age, size and the other variables. H1 would be supported if the relationship is positive and statistically significant.")

# ---------- 19 H2 H3
s=slide(); header(s,"Measures · H2 & H3","Four types of ties",19,"Illiès & Agathe")
cells=[(0,0,"Close work tie","Worked directly with the founder",TEAL),(1,0,"Distant work tie","Same former company, little contact",TEAL_L),
(0,1,"Close school tie","Same school, same years",RED),(1,1,"Distant school tie","Same school, different years",RED_L)]
for cx,cy,t,d,col in cells:
    x=0.6+cx*4.3; y=2.0+cy*1.7
    rect(s,x,y,4.1,1.5,col,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    dark=col in (TEAL,RED)
    txt(s,x+0.2,y+0.15,3.7,0.45,t,16,WHITE if dark else INK,True); txt(s,x+0.2,y+0.7,3.7,0.6,d,13,WHITE if dark else INK)
rect(s,9.4,2.0,3.3,3.2,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,9.6,2.15,3.0,0.4,"Test",16,INK,True)
txt(s,9.6,2.65,3.0,2.4,"One regression with all four shares. Compare coefficients with a Wald test.\n\nH2: close > distant (work)\nH3: distant > close (school)",13,INK)
notes(s,"Illiès: Not all affiliations are equal. We would split hires into four categories: proximal and distal employment ties, and proximal and distal educational ties. For example, a former colleague who worked directly with the founder is a proximal employment tie. Someone from the same former company with little contact is a distal tie.\nAgathe: We would put the share of hires in each category into one regression model and compare coefficients with a Wald test. H2 would be supported if proximal employment ties have a significantly stronger positive coefficient than distal ones. For H3, we expect the opposite for education: distal ties stronger than proximal ones.")

# ---------- 20 H4 measure
s=slide(); header(s,"Measures · H4","Guanxi quality on a five-point scale",20,"Illiès & Agathe")
for i,d in enumerate(["Trust","Reciprocity","Reliability","Information sharing"]):
    x=0.6+i*3.1
    rect(s,x,2.0,2.9,0.9,RED_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE); shape_text(s.shapes[-1],d,15,RED,True)
rect(s,0.6,3.2,12.1,1.3,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,0.9,3.35,11.5,1.0,"“The relationship between the founder and employees hired through previous affiliations is based on mutual trust.”",18,INK,italic=True)
for i in range(5):
    x=4.3+i*1.0
    rect(s,x,4.7,0.5,0.5,WHITE,MUTED,MSO_SHAPE.OVAL); txt(s,x,5.25,0.5,0.3,str(i+1),12,MUTED,align=PP_ALIGN.CENTER)
txt(s,0.6,5.8,12.1,0.8,"Test: moderation analysis with the interaction  hiring rate × guanxi quality. H4 is supported if it is positive and significant.",15,INK,align=PP_ALIGN.CENTER)
notes(s,"Illiès: To measure guanxi quality, we would use a five-point scale covering trust, reciprocity, reliability and information sharing. For example: \"The relationship between the founder and employees hired through previous affiliations is based on mutual trust.\" The founder answers.\nAgathe: To test H4, we would use moderation analysis, adding an interaction term between the affiliation-based hiring rate and guanxi quality. H4 would be supported if this coefficient is positive and significant: hiring through affiliations is then more beneficial when the relationship quality is high.")

# ---------- 21 Performance
s=slide(); header(s,"Measures","Performance, twelve months later",21,"Illiès & Agathe")
perf=[("Profits","Regression",TEAL),("Sales","Regression",TEAL),("Survival","Logistic regression: still operating or not",RED)]
for i,(a,b,col) in enumerate(perf):
    x=0.6+i*4.15
    rect(s,x,2.1,3.9,2.4,WHITE,LINE,MSO_SHAPE.ROUNDED_RECTANGLE)
    rect(s,x,2.1,3.9,0.12,col)
    txt(s,x+0.25,2.45,3.4,0.6,a,22,INK,True); txt(s,x+0.25,3.2,3.4,1.0,b,14,MUTED)
txt(s,0.6,4.9,12.1,0.5,"Same three outcomes as Rocha & Brymer, so results can be compared.",16,INK,align=PP_ALIGN.CENTER)
txt(s,0.6,5.6,12.1,0.5,"Survival is checked against the Qichacha register.",15,MUTED,align=PP_ALIGN.CENTER)
notes(s,"Illiès: Following Rocha and Brymer, we would measure performance through profits, sales and survival, twelve months after the first survey. We would check survival against the Qichacha company register.\nAgathe: We would analyze profits and sales with regression models. For survival, we would use logistic regression, because the outcome has two possibilities: still operating or not. Using three indicators shows whether our findings are consistent.\n(Note: the register line was changed from 'these figures' to 'survival', because profits and sales of small firms are usually not public in Qichacha.)")

# ---------- 22 Data quality
s=slide(); header(s,"Analysis","What we check and what we report",22,"Illiès & Agathe")
txt(s,0.6,1.95,5.5,0.4,"Before testing",16,INK,True)
for i,t in enumerate(["Missing values","Descriptive statistics","Reliability: Cronbach's alpha","Correlations between variables"]):
    txt(s,0.8,2.5+i*0.55,5.5,0.45,"✓  "+t,15,INK)
txt(s,6.6,1.95,5.5,0.4,"For every hypothesis",16,INK,True)
for i,t in enumerate(["Regression coefficients","p-values","95% confidence intervals"]):
    txt(s,6.8,2.5+i*0.55,5.5,0.45,"✓  "+t,15,INK)
# schematic moderation chart (expected pattern, not data)
ox,oy=8.0,6.6
ln=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,I(ox),I(oy),I(ox+4.2),I(oy)); ln.line.color.rgb=MUTED
ln=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,I(ox),I(oy),I(ox),I(oy-2.0)); ln.line.color.rgb=MUTED
l1=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,I(ox),I(oy-0.3),I(ox+4.0),I(oy-1.8)); l1.line.color.rgb=RED; l1.line.width=Pt(3)
l2=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,I(ox),I(oy-0.3),I(ox+4.0),I(oy-0.7)); l2.line.color.rgb=MUTED; l2.line.width=Pt(3)
txt(s,ox+2.6,oy-2.05,1.8,0.3,"High guanxi",11,RED,True); txt(s,ox+2.9,oy-0.65,1.8,0.3,"Low guanxi",11,MUTED,True)
txt(s,ox,oy+0.05,4.2,0.3,"Affiliation-based hiring →",11,MUTED,align=PP_ALIGN.CENTER)
txt(s,6.6,4.35,1.4,1.8,"Performance",11,MUTED)
txt(s,0.6,5.3,6.5,1.2,"H4 graph: how the link changes across levels of guanxi quality (expected pattern, not data).",13,MUTED,italic=True)
notes(s,"Illiès: Before testing the hypotheses, we would check missing values, descriptive statistics and the reliability of our scales with Cronbach's alpha. We would also check whether variables are too strongly correlated.\nAgathe: For every hypothesis, we would report regression coefficients, p-values and 95% confidence intervals. For H4, a graph would show how the effect of affiliation-based hiring changes across different levels of guanxi quality.\n(Note: 'low or high' was changed to 'across different levels', because the course says not to split a continuous variable into groups. The chart is labelled as an expected pattern.)")

# ---------- 23 Interpretation
s=slide(); header(s,"Analysis","What our analysis would answer",23,"Agathe")
qs=[("H1","Is hiring people you know linked to better performance?"),("H2 · H3","Which types of ties matter most?"),("H4","Does high-quality guanxi make these hires more valuable?")]
for i,(h,q) in enumerate(qs):
    y=2.0+i*1.25
    rect(s,0.6,y,1.6,1.0,TEAL,shape=MSO_SHAPE.ROUNDED_RECTANGLE); shape_text(s.shapes[-1],h,18,WHITE,True)
    txt(s,2.5,y+0.25,10,0.6,q,19,INK)
txt(s,0.6,6.0,12.1,0.6,"Even with two waves: associations, not causal effects.",16,RED,True,PP_ALIGN.CENTER)
notes(s,"Agathe: Overall, this analysis would show whether affiliation-based hiring is linked to better startup performance, which types of ties matter most, and whether high-quality guanxi makes these hires more valuable. However, even with two waves of data, we would identify associations, not causal effects. Antoine will now present the contributions and limitations of our proposal.")

# ---------- 24 Contributions
s=slide(); header(s,"Conclusion","Our study adds three things",24,"Antoine")
cons=[("1","Connects two streams","Affiliation-based hiring and guanxi, studied separately until now"),("2","Measures the relationship","Not just a shared past, but how strong the relationship really is"),("3","Tests Denmark's results in China","A new setting where guanxi is central")]
for i,(n,a,b) in enumerate(cons):
    x=0.6+i*4.15
    rect(s,x,2.1,3.9,3.0,LIGHT,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    txt(s,x+0.25,2.25,3.4,0.7,n,32,RED,True); txt(s,x+0.25,3.05,3.4,0.6,a,17,INK,True); txt(s,x+0.25,3.7,3.4,1.3,b,14,INK)
txt(s,0.6,5.6,12.1,0.6,"For founders: which contacts are worth hiring.",17,TEAL,True,PP_ALIGN.CENTER)
notes(s,"Antoine: To wrap up, our study adds three things. First, it connects two research streams that have been studied separately: affiliation-based hiring and guanxi. Second, it doesn't just look at whether a founder and a hire share a past workplace or school. It also looks at how strong their relationship really is, which the Danish data couldn't show. Third, it tests Rocha and Brymer's results in China. For founders, it could help them see which contacts are worth hiring.")

# ---------- 25 Limits
s=slide(); header(s,"Conclusion","Limits and next steps",25,"Antoine")
lims=[("Links, not causes","A survey cannot prove cause"),("Self-rated relationships","Founders may present them better than they are"),("Five big cities","Results may not apply everywhere in China")]
for i,(a,b) in enumerate(lims):
    y=2.0+i*1.2
    rect(s,0.6,y,7.4,1.0,RED_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    txt(s,0.85,y+0.1,7.0,0.4,a,16,RED,True); txt(s,0.85,y+0.52,7.0,0.4,b,13,INK)
rect(s,8.4,2.0,4.3,3.4,TEAL_L,shape=MSO_SHAPE.ROUNDED_RECTANGLE)
txt(s,8.65,2.15,3.9,0.4,"Next steps",16,TEAL,True)
txt(s,8.65,2.7,3.9,2.5,["• Compare China with other countries where ties matter","• Follow firms over a longer period"],14,INK)
notes(s,"Antoine: Our plan also has some limits. A survey shows links, not causes. Founders rate their own relationships, so they might present them better than they are. And we only cover five big cities, so the results may not apply everywhere in China. Future research could compare China with other countries where personal ties matter a lot, or follow firms over a longer period.")

# ---------- 26 Thank you
s=slide(INK)
txt(s,0.9,2.4,11.5,1.2,"Thank you",54,WHITE,True)
txt(s,0.9,3.8,11.5,0.6,"Questions?",24,C(0xF3,0xC9,0xC4))
txt(s,0.9,6.3,11.5,0.5,"Hiring People You Know · Affiliation-Based Hiring, Guanxi and Startup Performance in China",13,C(0x9C,0xA3,0xAF))
notes(s,"Antoine: thank the audience and open the Q&A.")

# ---------- 27 References
s=slide(); header(s,"References","References",27,"Antoine")
refs=["Brymer, R. A., & Rocha, V. (2024). Affiliation-based hiring in startups and the origins of organizational diversity. Personnel Psychology, 77(1), 23–52.",
"Chen, C. C., Chen, Y.-R., & Xin, K. (2004). Guanxi practices and trust in management: A procedural justice perspective. Organization Science, 15(2), 200–209.",
"Ko, W. W., & Liu, G. (2017). Overcoming the liability of smallness by recruiting through networks in China: A guanxi-based social capital perspective. International Journal of Human Resource Management, 28(11), 1499–1526.",
"Lazar, M., Miron-Spektor, E., Chen, G., Goldfarb, B., Erez, M., & Agarwal, R. (2022). Forming entrepreneurial teams: Mixing business and friendship to create transactive memory systems for enhanced success. Academy of Management Journal, 65(4), 1110–1138.",
"Rocha, V., & Brymer, R. A. (2025). We go way back: Affiliation-based hiring and young firm performance. Strategic Management Journal, 46(3), 723–749."]
for i,r in enumerate(refs):
    txt(s,0.6,1.9+i*0.95,12.1,0.9,r,13,INK)
notes(s,"References slide.")

prs.save("/tmp/deck/Hiring_People_You_Know_Proposal.pptx")
print(len(prs.slides.__iter__.__self__._sldIdLst))
