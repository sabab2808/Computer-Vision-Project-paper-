exec(open('make_figs.py').read().split('# ---- Fig6')[0].split('# ---- Fig1')[0])  # reuse setup only
import pandas as pd, numpy as np
from PIL import Image, ImageDraw, ImageFont
oof=pd.read_csv(P+'lfw_10fold_oof_predictions.csv')
# ---- Fig6 ablation
ab=pd.read_csv(P+'lfw_alignment_ablation_summary.csv').set_index('method')
mets=[('accuracy','Accuracy'),('recall_TAR','TAR'),('TAR_at_FAR_1_percent','TAR@FAR≤1%'),('precision','Precision')]
fig,ax=plt.subplots(figsize=(W,2.1)); x=np.arange(len(mets)); w=0.36
for k,(m,c,h) in enumerate([('Aligned','0.25','////'),('Unaligned','white','....')]):
    v=[ab.loc[m,a]*100 for a,_ in mets]
    bars=ax.bar(x+(k-0.5)*w,v,w,fc=c,ec='k',lw=0.5,hatch=h if c=='white' else None,label=m)
    for xi,vi in zip(x+(k-0.5)*w,v): ax.text(xi,vi+0.08,f'{vi:.2f}',ha='center',fontsize=5.8)
ax.set_xticks(x); ax.set_xticklabels([n for _,n in mets]); ax.set_ylim(93.5,101.2); ax.set_ylabel('Percent (%)'); ax.set_yticks([94,96,98,100])
ax.legend(frameon=False,loc='upper center',ncol=2)
save(fig,'fig06_alignment_ablation.png')
# ---- Fig7 open-set
ks=pd.read_csv(P+'lfw_open_set_known_scores.csv'); us=pd.read_csv(P+'lfw_open_set_unknown_test_scores.csv')
th=pd.read_csv(P+'lfw_open_set_threshold.csv').threshold[0]
fig,(a,b)=plt.subplots(1,2,figsize=(W,2.0),gridspec_kw={'width_ratios':[1.5,1]})
bins=np.linspace(0,1,41)
a.hist(ks.max_similarity,bins=bins,fc='white',ec='k',lw=0.5,hatch='////',label='Known probes (2,428)')
a.hist(us.max_similarity,bins=bins,fc='0.75',ec='k',lw=0.3,label='Unknown test (1,596)')
a.axvline(th,color='k',ls='--',lw=0.8); a.set_xlabel('Max gallery similarity'); a.set_ylabel('Probes'); a.legend(frameon=False,fontsize=5.8,loc='upper right')
a.text(th+0.02,a.get_ylim()[1]*0.5,f'τ={th:.3f}',fontsize=6)
v=[2041,20,367]; lab=['Correct','Wrong\nID','Rejected']
b.bar(range(3),v,fc=['0.25','0.6','white'],ec='k',lw=0.5,hatch=None)
for i,vi in enumerate(v): b.text(i,vi+30,f'{vi:,}',ha='center',fontsize=6)
b.set_xticks(range(3)); b.set_xticklabels(lab,fontsize=6); b.set_ylabel('Known probes'); b.set_ylim(0,2300)
fig.tight_layout(w_pad=0.6); save(fig,'fig07_open_set.png')
# ---- Fig8 attributes
at=pd.read_csv(P+'lfw_attribute_analysis.csv')
fig,ax=plt.subplots(figsize=(W,2.1)); atts=['Eyeglasses','Wearing Hat','Harsh Lighting']; grs=['Both present','Both absent','Mixed']
x=np.arange(3); w=0.26
for k,g in enumerate(grs):
    v=[at[(at.attribute==a)&(at.group==g)].accuracy.iloc[0]*100 for a in atts]
    ax.bar(x+(k-1)*w,v,w,fc=['0.25','white','0.7'][k],ec='k',lw=0.5,hatch=[None,'////',None][k],label=g)
    for xi,vi in zip(x+(k-1)*w,v): ax.text(xi,vi+0.05,f'{vi:.1f}',ha='center',fontsize=5.5)
ax.set_xticks(x); ax.set_xticklabels(['Eyeglasses','Hat','Harsh lighting']); ax.set_ylim(94,100.8); ax.set_ylabel('Pair accuracy (%)'); ax.set_yticks([94,96,98,100])
ax.legend(frameon=False,ncol=3,loc='upper center',fontsize=6)
save(fig,'fig08_attributes.png')
# ---- Fig9 detector comparison
fig,(a,b)=plt.subplots(1,2,figsize=(W,1.9))
a.bar([0,1],[99.23,100.0],fc=['white','0.4'],ec='k',lw=0.5,hatch=None); a.set_xticks([0,1]); a.set_xticklabels(['Haar','SCRFD']); a.set_ylim(98.5,100.3)
for i,v in enumerate([99.23,100.0]): a.text(i,v+0.04,f'{v:.2f}%',ha='center',fontsize=6)
a.set_ylabel('Coverage (%)'); a.set_title('(a) Images with ≥1 face',fontsize=6.5)
b.bar([0,1],[598,1542],fc=['white','0.4'],ec='k',lw=0.5); b.set_xticks([0,1]); b.set_xticklabels(['Haar','SCRFD'])
for i,v in enumerate([598,1542]): b.text(i,v+30,f'{v:,}',ha='center',fontsize=6)
b.set_ylabel('Images'); b.set_ylim(0,1800); b.set_title('(b) Images with >1 detection',fontsize=6.5)
fig.tight_layout(w_pad=0.8); save(fig,'fig09_detector_comparison.png')
# ---- Fig10 latency
ls=pd.read_csv(P+'lfw_detector_latency_summary.csv'); print(ls.columns.tolist())
fig,(a,b)=plt.subplots(1,2,figsize=(W,1.9),gridspec_kw={'width_ratios':[1.6,1]})
x=np.arange(3); w=0.36
for k,(d,c) in enumerate([('Haar Cascade','white'),('InsightFace','0.4')]):
    r=ls[ls.detector==d].iloc[0]; v=[r.mean_latency_ms,r.median_latency_ms,r.p95_latency_ms]
    a.bar(x+(k-0.5)*w,v,w,fc=c,ec='k',lw=0.5,label='Haar' if k==0 else 'SCRFD')
    for xi,vi in zip(x+(k-0.5)*w,v): a.text(xi,vi*1.12,f'{vi:.0f}',ha='center',fontsize=5.5)
a.set_yscale('log'); a.set_xticks(x); a.set_xticklabels(['Mean','Median','P95']); a.set_ylabel('Latency (ms, log)'); a.set_ylim(5,900); a.legend(frameon=False,fontsize=6,loc='upper left')
fps=[ls[ls.detector=='Haar Cascade'].average_fps.iloc[0],ls[ls.detector=='InsightFace'].average_fps.iloc[0]]
b.bar([0,1],fps,fc=['white','0.4'],ec='k',lw=0.5); b.axhline(10,color='k',ls='--',lw=0.7); b.text(1.45,10.8,'10 FPS',fontsize=5.8,ha='right')
for i,v in enumerate(fps): b.text(i,v+1,f'{v:.1f}',ha='center',fontsize=6)
b.set_xticks([0,1]); b.set_xticklabels(['Haar','SCRFD']); b.set_ylabel('Detector-only FPS'); b.set_ylim(0,55)
fig.tight_layout(w_pad=0.8); save(fig,'fig10_latency.png')
# ---- Fig11 face-count diagnostic
fig,ax=plt.subplots(figsize=(W,1.9)); x=np.arange(2); w=0.36
vals={'Accuracy':[99.12,92.68],'TAR':[99.74,85.87]}
for k,(n,c) in enumerate([('Accuracy','0.25'),('TAR','white')]):
    ax.bar(x+(k-0.5)*w,vals[n],w,fc=c,ec='k',lw=0.5,hatch='////' if c=='white' else None,label=n)
    for xi,vi in zip(x+(k-0.5)*w,vals[n]): ax.text(xi,vi+0.4,f'{vi:.2f}',ha='center',fontsize=6)
ax.set_xticks(x); ax.set_xticklabels(['Both images: one SCRFD face\n(3,869 pairs)','≥1 image: multiple SCRFD faces\n(2,131 pairs)'],fontsize=6.3)
ax.set_ylim(80,102); ax.set_ylabel('Percent (%)'); ax.legend(frameon=False,loc='upper right',ncol=2,fontsize=6)
save(fig,'fig11_face_count_diagnostic.png')
# ---- Fig12 failure thumbnails from the project's own inspection sheet
sh=Image.open(P+'lfw_failure_inspection_sheet.png').convert('RGB'); Wd,Hd=sh.size; cw=Wd/5; rh=Hd/6
def cell(idx):
    r,c=divmod(idx,5); box=(int(c*cw+0.03*cw),int(r*rh+0.17*rh),int((c+1)*cw-0.03*cw),int((r+1)*rh-0.01*rh))
    im=sh.crop(box); a=np.array(im); m=(a<245).any(axis=2); ys,xs=np.where(m); return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
sel=[(1,'Case 2'),(6,'Case 7'),(10,'Case 11'),(16,'Case 17'),(13,'Case 14'),(15,'Case 16')]
T=330; canvas=Image.new('RGB',(3*T+4*8,2*(T+34)+8),'white'); d=ImageDraw.Draw(canvas)
font=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',24)
for k,(idx,lab) in enumerate(sel):
    im=cell(idx).resize((T,T)); r,c=divmod(k,3); x0=8+c*(T+8); y0=8+r*(T+34)
    canvas.paste(im,(x0,y0+30)); d.text((x0+T//2,y0+14),lab,fill='black',font=font,anchor='mm')
canvas.save(O+'fig12_failure_examples.png')
# ---- Fig13 Gradio composite (crops of the real screenshots)
S="../demo/screenshots/"
SHOTS={21:"demo_different_people_no_match.png",22:"demo_same_person_match_1.png",23:"demo_same_person_match_2.png"}
def shot(n): return Image.open(S+SHOTS[n]).convert('RGB')
K=1920/1456
def sc_(b): return tuple(int(v*K) for v in b)
rows=[(22,(272,171,546,326),(910,171,1185,510),(100,592,300,680),'(a) same person'),
      (23,(254,82,718,604),(868,82,1051,326),(255,664,420,730),'(b) same person (pose/occlusion)'),
      (21,(272,171,546,513),(910,171,1185,510),(100,592,300,680),'(c) different people')]
H=170; parts=[]
for n,b1,b2,br,lab in rows:
    s=shot(n); i1=s.crop(sc_(b1)); i2=s.crop(sc_(b2)); rs=s.crop(sc_(br))
    i1=i1.resize((int(i1.width*H/i1.height),H)); i2=i2.resize((int(i2.width*H/i2.height),H))
    sc=2.2; rs=rs.resize((int(rs.width*sc),int(rs.height*sc)))
    wtot=i1.width+i2.width+rs.width+40; row=Image.new('RGB',(wtot,max(H,rs.height)+36),'white'); dd=ImageDraw.Draw(row)
    dd.text((0,0),lab,fill='black',font=font)
    row.paste(i1,(0,34)); row.paste(i2,(i1.width+10,34)); row.paste(rs.convert('RGB'),(i1.width+i2.width+30,34))
    parts.append(row)
Wm=max(p.width for p in parts); canvas=Image.new('RGB',(Wm,sum(p.height for p in parts)+10*len(parts)),'white'); y=0
for p in parts: canvas.paste(p,(0,y)); y+=p.height+10
canvas.save(O+'fig13_gradio_demo.png'); print(canvas.size)
