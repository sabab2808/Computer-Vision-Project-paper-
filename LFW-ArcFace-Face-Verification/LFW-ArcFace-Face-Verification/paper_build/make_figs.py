import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from sklearn.metrics import roc_curve, roc_auc_score
from PIL import Image
P='../results/'; O='../figures/'
plt.rcParams.update({'font.family':'Liberation Serif','font.size':7.5,'axes.linewidth':0.6,'axes.labelsize':7.5,
 'xtick.labelsize':7,'ytick.labelsize':7,'legend.fontsize':6.5,'figure.dpi':300,'savefig.dpi':300,'axes.grid':False,
 'xtick.major.width':0.5,'ytick.major.width':0.5,'mathtext.fontset':'stix'})
W=3.4
GR=['0.15','0.55','0.8']; HT=['////','....','xxxx']
def save(fig,n): fig.savefig(O+n,bbox_inches='tight',pad_inches=0.03); plt.close(fig)

oof=pd.read_csv(P+'lfw_10fold_oof_predictions.csv')
fr=pd.read_csv(P+'lfw_10fold_results.csv')
# ---- Fig1 architecture
fig,ax=plt.subplots(figsize=(W,3.35)); ax.set_xlim(0,10); ax.set_ylim(0,13.4); ax.axis('off')
def box(x,y,w,h,t,fc='white',ls='-'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02,rounding_size=0.15',fc=fc,ec='k',lw=0.7,ls=ls))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=6.6,linespacing=1.15)
def arr(x1,y1,x2,y2):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=7,lw=0.7,color='k'))
box(0.2,11.4,4.4,1.5,'Input image\n(LFW 250×250 / upload)')
box(5.4,11.4,4.4,1.5,'SCRFD detector\n(buffalo_l, CPU/ONNX)')
box(5.4,9.0,4.4,1.7,'Face selection\n(largest bbox; demo:\nexactly one face)')
box(0.2,9.0,4.4,1.7,'Five-point landmarks\n(eyes, nose, mouth\ncorners)')
box(0.2,6.6,4.4,1.7,'Similarity-transform\nalignment\n(112×112 crop)')
box(5.4,6.6,4.4,1.7,'ArcFace recognition\nnetwork (ONNX)\n512-d embedding')
box(5.4,4.4,4.4,1.5,'L2 normalisation\n||x||=1')
box(0.2,4.4,4.4,1.5,'Cosine similarity\ns = x·y')
box(0.2,1.9,4.4,1.8,'Verification:\ns ≥ τ → MATCH\n(10-fold calibrated τ)',fc='0.9')
box(5.4,1.9,4.4,1.8,'Open-set ID:\nmax_g s ≥ τ_os → label\nelse "unknown"',fc='0.9')
ax.text(5,0.55,'Gallery: one enrolled embedding per identity',ha='center',fontsize=6.3,style='italic')
arr(4.6,12.15,5.4,12.15); arr(7.6,11.4,7.6,10.7); arr(5.4,9.85,4.6,9.85); arr(2.4,9.0,2.4,8.3)
arr(4.6,7.45,5.4,7.45); arr(7.6,6.6,7.6,5.9); arr(5.4,5.15,4.6,5.15); arr(2.4,4.4,2.4,3.7)
arr(4.6,4.6,6.2,3.7)
save(fig,'fig01_architecture.png')

# ---- Fig2 alignment schematic (ArcFace 112x112 reference template; schematic only)
tpl=np.array([[38.2946,51.6963],[73.5318,51.5014],[56.0252,71.7366],[41.5493,92.3655],[70.7299,92.2041]])
fig,ax=plt.subplots(figsize=(W,1.75)); ax.axis('off')
ax1=fig.add_axes([0.02,0.02,0.44,0.9]); ax2=fig.add_axes([0.56,0.02,0.40,0.9])
for a in (ax1,ax2): a.set_aspect('equal'); a.set_xticks([]); a.set_yticks([])
# left: a synthetic tilted/shifted detection (illustrative)
th=np.deg2rad(-14); R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])
src=(tpl-56)@R.T*0.78+np.array([60,62])
ax1.set_xlim(0,125); ax1.set_ylim(125,0); ax1.add_patch(Rectangle((1,1),123,123,fc='0.93',ec='k',lw=0.6))
ax1.plot(src[:,0],src[:,1],'ko',ms=3)
for i,(n) in enumerate(['LE','RE','N','LM','RM']): ax1.text(src[i,0]+4,src[i,1]-3,n,fontsize=6)
ax1.set_title('(a) detected landmarks\n(illustrative pose offset)',fontsize=6.5)
ax2.set_xlim(0,112); ax2.set_ylim(112,0); ax2.add_patch(Rectangle((0,0),112,112,fc='0.93',ec='k',lw=0.6))
ax2.plot(tpl[:,0],tpl[:,1],'ko',ms=3)
for i,(n) in enumerate(['LE','RE','N','LM','RM']): ax2.text(tpl[i,0]+4,tpl[i,1]-3,n,fontsize=6)
ax2.set_title('(b) 112×112 reference template',fontsize=6.5)
fig.text(0.49,0.45,'→',fontsize=14,ha='center')
save(fig,'fig02_alignment_schematic.png')

# ---- Fig3 similarity distributions
fig,ax=plt.subplots(figsize=(W,2.1))
b=np.linspace(-0.2,1.0,61)
ax.hist(oof.similarity[oof.label==0],bins=b,fc='0.75',ec='k',lw=0.3,label='Impostor pairs (n=3000)',alpha=0.95)
ax.hist(oof.similarity[oof.label==1],bins=b,fc='white',ec='k',lw=0.5,hatch='////',label='Genuine pairs (n=3000)',alpha=0.9)
ax.axvline(fr.threshold.median(),color='k',ls='--',lw=0.8); ax.text(fr.threshold.median()+0.01,ax.get_ylim()[1]*0.92,'median fold\nthreshold 0.142',fontsize=6)
ax.set_xlabel('Cosine similarity'); ax.set_ylabel('Number of pairs'); ax.legend(frameon=False,loc='upper right')
save(fig,'fig03_similarity_distribution.png')

# ---- Fig4 ROC
fpr,tpr,_=roc_curve(oof.label,oof.similarity); auc=roc_auc_score(oof.label,oof.similarity)
fig,ax=plt.subplots(figsize=(W,2.3))
ax.semilogx(np.maximum(fpr,1e-4),tpr,'k',lw=1,label=f'ArcFace (AUC = {auc:.4f})')
tar1=tpr[fpr<=0.01].max(); ax.plot(0.01,tar1,'ks',ms=4,label=f'FAR ≤ 1%: TAR = {tar1*100:.2f}%')
ax.plot(34/3000,2844/3000,'ko',mfc='white',ms=4,label='OOF fold-threshold point\n(FAR 1.13%, TAR 94.80%)')
ax.axvline(0.01,color='0.6',lw=0.5,ls=':')
ax.set_xlim(1e-4,1); ax.set_ylim(0.85,1.005); ax.set_xlabel('False acceptance rate (log scale)'); ax.set_ylabel('True acceptance rate')
ax.legend(frameon=False,loc='lower right'); ax.grid(True,which='major',lw=0.3,color='0.8')
save(fig,'fig04_roc.png')

# ---- Fig5 confusion matrix
cm=np.array([[2966,34],[156,2844]])
fig,ax=plt.subplots(figsize=(2.3,2.1)); ax.imshow(cm,cmap='Greys',vmin=0,vmax=6000)
for i in range(2):
    for j in range(2): ax.text(j,i,f'{cm[i,j]:,}',ha='center',va='center',fontsize=9,color='white' if cm[i,j]>1500 else 'black')
ax.set_xticks([0,1]); ax.set_yticks([0,1]); ax.set_xticklabels(['NO MATCH','MATCH']); ax.set_yticklabels(['Impostor','Genuine'])
ax.set_xlabel('Predicted'); ax.set_ylabel('True')
save(fig,'fig05_confusion_matrix.png')

# ---- Fig6 ablation
ab=pd.read_csv(P+'lfw_alignment_ablation_summary.csv'); print(ab.columns.tolist()); print(ab)
