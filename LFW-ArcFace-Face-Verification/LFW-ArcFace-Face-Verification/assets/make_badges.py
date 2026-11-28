"""Generate offline badge PNGs (no external service needed)."""
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def badge(fn,label,value,color,h=22,fs=12,scale=3,lc='#555555'):
    f=ImageFont.truetype(F,fs*scale); H=h*scale; pad=9*scale
    tw=lambda t:int(f.getlength(t))
    lw,vw=tw(label)+2*pad,tw(value)+2*pad; W=lw+vw
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W-1,H-1),radius=4*scale,fill=255)
    base=Image.new('RGBA',(W,H),(0,0,0,0)); b=ImageDraw.Draw(base)
    b.rectangle((0,0,lw,H),fill=lc); b.rectangle((lw,0,W,H),fill=color)
    im.paste(base,(0,0),m); d=ImageDraw.Draw(im)
    d.text((pad,H/2),label,font=f,fill='white',anchor='lm'); d.text((lw+pad,H/2),value,font=f,fill='white',anchor='lm')
    im.save(fn)
big=[('paper','PAPER','IEEE-style PDF','#b31b1b'),('demo','DEMO','Gradio app','#F97316'),('notebook','NOTEBOOK','Kaggle experiments','#0f8fb8')]
for n,l,v,c in big: badge(f'badges/{n}.png',l,v,c,h=34,fs=14)
small=[('python','Python','3.10+','#3776AB'),('insightface','InsightFace','buffalo_l','#0A66C2'),('onnx','ONNX Runtime','CPU','#005CED'),
 ('opencv','OpenCV','Haar baseline','#5C3EE8'),('dataset','Dataset','LFW View 2','#2E7D32'),('license','License','MIT','#c9a400'),('course','CSE437','Computer Vision','#8A2BE2')]
for n,l,v,c in small: badge(f'badges/{n}.png',l,v,c)
