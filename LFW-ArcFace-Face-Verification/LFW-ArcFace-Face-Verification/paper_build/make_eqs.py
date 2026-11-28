import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, json
from PIL import Image
plt.rcParams.update({'mathtext.fontset':'stix','font.family':'STIXGeneral'})
E={
1:r'$(\hat{s},\hat{R},\hat{t})=\arg\min_{s,R,t}\ \sum_{i=1}^{5}\left\|\,sR\,l_i+t-l_i^{\prime}\right\|^{2}$',
2:r'$s(x,y)=\dfrac{x\cdot y}{\|x\|\,\|y\|}$',
3:r'$\tau_k=\mathrm{nextafter}\,(n_{(a+1)},+\infty)$',
4:r'$\mathrm{Accuracy}=\dfrac{TP+TN}{TP+TN+FP+FN}$',
5:r'$\mathrm{Precision}=\dfrac{TP}{TP+FP}$',
6:r'$\mathrm{Recall}=\mathrm{TAR}=\dfrac{TP}{TP+FN}$',
7:r'$\mathrm{FAR}=\dfrac{FP}{FP+TN}$',
8:r'$F_1=\dfrac{2\cdot\mathrm{Precision}\cdot\mathrm{Recall}}{\mathrm{Precision}+\mathrm{Recall}}$',
9:r'$\mathrm{Rank\text{-}1}=\dfrac{1}{|K|}\sum_{p\in K}\mathbf{1}\left[\mathrm{id}(\hat{g}(p))=\mathrm{id}(p)\right]$',
10:r'$\mathrm{DIR}=\dfrac{1}{|K|}\sum_{p\in K}\mathbf{1}\left[\mathrm{id}(\hat{g}(p))=\mathrm{id}(p)\wedge s_{\max}(p)\geq\tau_{os}\right]$',
11:r'$\mathrm{FPIR}=\dfrac{\left|\{u\in U:\ s_{\max}(u)\geq\tau_{os}\}\right|}{|U|}$',
12:r'$\mathrm{FPS}=\dfrac{1}{\bar{L}\,(\mathrm{s})}=\dfrac{1000}{\bar{L}\,(\mathrm{ms})}$'}
dims={}
for k,t in E.items():
    fs=10
    fig=plt.figure(figsize=(0.1,0.1)); fig.text(0,0,t,fontsize=fs,ha='left',va='bottom')
    fig.savefig(f'eqs/eq{k:02d}.png',dpi=400,bbox_inches='tight',pad_inches=0.03,transparent=True); plt.close(fig)
    dims[k]=Image.open(f'eqs/eq{k:02d}.png').size
json.dump(dims,open('eqdims.json','w')); print({k:(round(w/400,2),round(h/400,2)) for k,(w,h) in dims.items()})
