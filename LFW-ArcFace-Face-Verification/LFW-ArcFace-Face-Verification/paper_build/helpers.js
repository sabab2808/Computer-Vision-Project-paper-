const d = require('docx');
const fs = require('fs');
const dims = JSON.parse(fs.readFileSync('dims.json'));
const FONT = 'Times New Roman';
const COLW = 5040; // one column in DXA (3.5 in)

// ---------- numbering registries ----------
const FIGS = ['arch','align','dist','roc','cm','open','det','lat','abl','attr','diag','fail','demo'];
const FIGFILE = {arch:'fig01_architecture.png',align:'fig02_alignment_schematic.png',dist:'fig03_similarity_distribution.png',roc:'fig04_roc.png',cm:'fig05_confusion_matrix.png',open:'fig07_open_set.png',det:'fig09_detector_comparison.png',lat:'fig10_latency.png',abl:'fig06_alignment_ablation.png',attr:'fig08_attributes.png',diag:'fig11_face_count_diagnostic.png',fail:'fig12_failure_examples.png',demo:'fig13_gradio_demo.png'};
const TABS = ['dataset','env','official','folds','open','det','lat','abl','attr','failsum','fnfp','demo','appx'];
const ROM = ['','I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV'];
const F = k => `Fig. ${FIGS.indexOf(k)+1}`;
const T = k => `Table ${ROM[TABS.indexOf(k)+1]}`;

// ---------- references (numbered by first citation) ----------
const REFS = {
 LFW07:'G. B. Huang, M. Ramesh, T. Berg, and E. Learned-Miller, “Labeled Faces in the Wild: A database for studying face recognition in unconstrained environments,” Univ. Massachusetts Amherst, Amherst, MA, USA, Tech. Rep. 07-49, Oct. 2007.',
 LFW14:'G. B. Huang and E. Learned-Miller, “Labeled Faces in the Wild: Updates and new reporting procedures,” Univ. Massachusetts Amherst, Amherst, MA, USA, Tech. Rep. UM-CS-2014-003, 2014.',
 ARC:'J. Deng, J. Guo, N. Xue, and S. Zafeiriou, “ArcFace: Additive angular margin loss for deep face recognition,” in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, Long Beach, CA, USA, Jun. 2019, pp. 4685–4694, doi: 10.1109/CVPR.2019.00482.',
 GUN:'M. Günther, S. Cruz, E. M. Rudd, and T. E. Boult, “Toward open-set face recognition,” in *Proc. IEEE Conf. Comput. Vis. Pattern Recognit. Workshops (CVPRW)*, Honolulu, HI, USA, Jul. 2017, pp. 573–582, doi: 10.1109/CVPRW.2017.85.',
 SCH:'W. J. Scheirer, A. de Rezende Rocha, A. Sapkota, and T. E. Boult, “Toward open set recognition,” *IEEE Trans. Pattern Anal. Mach. Intell.*, vol. 35, no. 7, pp. 1757–1772, Jul. 2013, doi: 10.1109/TPAMI.2012.256.',
 KUM:'N. Kumar, A. C. Berg, P. N. Belhumeur, and S. K. Nayar, “Attribute and simile classifiers for face verification,” in *Proc. IEEE Int. Conf. Comput. Vis. (ICCV)*, Kyoto, Japan, Sep. 2009, pp. 365–372, doi: 10.1109/ICCV.2009.5459250.',
 VJ:'P. Viola and M. Jones, “Rapid object detection using a boosted cascade of simple features,” in *Proc. IEEE Comput. Soc. Conf. Comput. Vis. Pattern Recognit. (CVPR)*, Kauai, HI, USA, Dec. 2001, vol. 1, pp. I-511–I-518, doi: 10.1109/CVPR.2001.990517.',
 LM:'R. Lienhart and J. Maydt, “An extended set of Haar-like features for rapid object detection,” in *Proc. IEEE Int. Conf. Image Process. (ICIP)*, Rochester, NY, USA, Sep. 2002, vol. 1, pp. I-900–I-903, doi: 10.1109/ICIP.2002.1038171.',
 CV:'G. Bradski, “The OpenCV library,” *Dr. Dobb’s J. Softw. Tools*, 2000.',
 SCRFD:'J. Guo, J. Deng, A. Lattas, and S. Zafeiriou, “Sample and computation redistribution for efficient face detection,” in *Proc. Int. Conf. Learn. Represent. (ICLR)*, 2022. [Online]. Available: https://arxiv.org/abs/2105.04714',
 IF:'InsightFace Project, “InsightFace: 2D and 3D face analysis project,” GitHub repository. [Online]. Available: https://github.com/deepinsight/insightface',
 MTCNN:'K. Zhang, Z. Zhang, Z. Li, and Y. Qiao, “Joint face detection and alignment using multitask cascaded convolutional networks,” *IEEE Signal Process. Lett.*, vol. 23, no. 10, pp. 1499–1503, Oct. 2016, doi: 10.1109/LSP.2016.2603342.',
 UM:'S. Umeyama, “Least-squares estimation of transformation parameters between two point patterns,” *IEEE Trans. Pattern Anal. Mach. Intell.*, vol. 13, no. 4, pp. 376–380, Apr. 1991, doi: 10.1109/34.88573.',
 GR:'A. Abid, A. Abdalla, A. Abid, D. Khan, A. Alfozan, and J. Zou, “Gradio: Hassle-free sharing and testing of ML models in the wild,” arXiv:1906.02569, 2019.',
};
const order = [];
function c1(k){ if(!REFS[k]) throw new Error('no ref '+k); if(!order.includes(k)) order.push(k); return order.indexOf(k)+1; }
// cite('A','B') -> "[1], [2]"
function cite(...ks){ return ks.map(k=>`[${c1(k)}]`).join(', '); }

// ---------- inline markup: *italic*, _{sub}, ^{sup} ----------
function runs(str, o={}){
  const out=[]; const base={font:FONT,size:o.size||20,bold:o.bold,italics:o.italics,smallCaps:o.smallCaps,allCaps:o.allCaps};
  const re=/(\*[^*]+\*|_\{[^}]*\}|\^\{[^}]*\})/g; let last=0,m;
  while((m=re.exec(str))){
    if(m.index>last) out.push(new d.TextRun({...base,text:str.slice(last,m.index)}));
    const t=m[0];
    if(t[0]==='*') out.push(new d.TextRun({...base,text:t.slice(1,-1),italics:!base.italics}));
    else if(t[0]==='_') out.push(new d.TextRun({...base,text:t.slice(2,-1),subScript:true}));
    else out.push(new d.TextRun({...base,text:t.slice(2,-1),superScript:true}));
    last=m.index+t.length;
  }
  if(last<str.length) out.push(new d.TextRun({...base,text:str.slice(last)}));
  return out;
}
const sp=(b,a,l)=>({before:b,after:a,line:l||228});
function body(str,o={}){ return new d.Paragraph({alignment:d.AlignmentType.JUSTIFIED,indent:o.noindent?undefined:{firstLine:200},spacing:sp(0,o.after??60),children:runs(str,{size:20})}); }
function h1(num,title){ return new d.Paragraph({heading:d.HeadingLevel.HEADING_1,alignment:d.AlignmentType.CENTER,keepNext:true,spacing:{before:140,after:60,line:250,lineRule:'auto'},children:[new d.TextRun({font:FONT,size:20,smallCaps:true,text:`${num}. ${title}`})]}); }
function h2(letter,title){ return new d.Paragraph({heading:d.HeadingLevel.HEADING_2,keepNext:true,spacing:{before:80,after:40,line:250,lineRule:'auto'},children:[new d.TextRun({font:FONT,size:20,italics:true,text:`${letter}. ${title}`})]}); }

// ---------- figures ----------
function figure(key,caption,widthIn){
  const f=FIGFILE[key]; const [pw,ph]=dims[f]; const wpx=Math.round((widthIn||3.4)*96); const hpx=Math.round(wpx*ph/pw);
  return [
   new d.Paragraph({alignment:d.AlignmentType.CENTER,keepNext:true,spacing:{before:60,after:30},children:[new d.ImageRun({type:'png',data:fs.readFileSync('../figures/'+f),transformation:{width:wpx,height:hpx},altText:{title:key,description:caption,name:key}})]}),
   new d.Paragraph({alignment:d.AlignmentType.JUSTIFIED,spacing:{before:0,after:100,line:225,lineRule:'auto'},children:[...runs(`Fig. ${FIGS.indexOf(key)+1}. `,{size:16}),...runs(caption,{size:16})]})
  ];
}
// ---------- tables ----------
const NB={style:d.BorderStyle.NONE,size:0,color:'FFFFFF'};
function table(key,title,cols,rows,o={}){
  const widths=o.widths; const al=o.align||cols.map(()=>d.AlignmentType.LEFT); const sz=o.size||15;
  const line=(t,s)=>({style:d.BorderStyle.SINGLE,size:s,color:'000000'});
  const mk=(txt,i,hdr,last,rowIdx)=>new d.TableCell({width:{size:widths[i],type:d.WidthType.DXA},margins:{top:15,bottom:15,left:40,right:40},
     borders:{top:hdr&&rowIdx===0?line(0,8):NB,bottom:hdr?line(0,4):(last?line(0,8):NB),left:NB,right:NB},
     children:[new d.Paragraph({alignment:hdr?d.AlignmentType.CENTER:al[i],spacing:{before:0,after:0,line:240,lineRule:'auto'},children:runs(String(txt),{size:sz,bold:hdr})})]});
  const trs=[new d.TableRow({tableHeader:true,cantSplit:true,children:cols.map((c,i)=>mk(c,i,true,false,0))}),
    ...rows.map((r,ri)=>new d.TableRow({cantSplit:true,children:r.map((c,i)=>mk(c,i,false,ri===rows.length-1,ri+1))}))];
  return [
   new d.Paragraph({alignment:d.AlignmentType.CENTER,keepNext:true,spacing:{before:80,after:0,line:240,lineRule:'auto'},children:[new d.TextRun({font:FONT,size:16,smallCaps:true,text:`Table ${ROM[TABS.indexOf(key)+1]}`})]}),
   new d.Paragraph({alignment:d.AlignmentType.CENTER,keepNext:true,spacing:{before:0,after:40,line:240,lineRule:'auto'},children:[new d.TextRun({font:FONT,size:16,smallCaps:true,text:title})]}),
   new d.Table({width:{size:widths.reduce((a,b)=>a+b,0),type:d.WidthType.DXA},columnWidths:widths,rows:trs}),
   new d.Paragraph({spacing:{before:0,after:80},children:[]})
  ];
}
// ---------- equations ----------
const MR=t=>new d.MathRun(t);
const EQIMG=process.env.EQ_MODE==='img'; const eqd=EQIMG?JSON.parse(fs.readFileSync('eqdims.json')):null;
function eq(num,mathChildren){
  if(EQIMG){ const [w,hh]=eqd[num]; const wp=Math.round(w/400*96), hp=Math.round(hh/400*96);
    return new d.Paragraph({tabStops:[{type:d.TabStopType.CENTER,position:2520},{type:d.TabStopType.RIGHT,position:COLW}],spacing:{before:40,after:60},
     children:[new d.TextRun({font:FONT,size:20,children:[new d.Tab()]}),new d.ImageRun({type:'png',data:fs.readFileSync('eqs/eq'+String(num).padStart(2,'0')+'.png'),transformation:{width:wp,height:hp},altText:{title:'eq'+num,description:'Equation '+num,name:'eq'+num}}),new d.TextRun({font:FONT,size:20,children:[new d.Tab(),`(${num})`]})]}); }
  return new d.Paragraph({tabStops:[{type:d.TabStopType.CENTER,position:2520},{type:d.TabStopType.RIGHT,position:COLW}],spacing:{before:40,after:60,line:240,lineRule:'auto'},
    children:[new d.TextRun({font:FONT,size:20,children:[new d.Tab()]}),new d.Math({children:mathChildren}),new d.TextRun({font:FONT,size:20,children:[new d.Tab(),`(${num})`]})]});
}
module.exports={d,fs,FONT,COLW,F,T,cite,order,REFS,runs,body,h1,h2,figure,table,eq,MR,FIGS,TABS,ROM};
