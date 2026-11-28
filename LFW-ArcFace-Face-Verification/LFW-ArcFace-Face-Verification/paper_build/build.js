const H=require('./helpers.js'); const {d,fs,FONT,COLW,runs,table,REFS,order,T}=H;
const {kids}=require('./content.js');
const L=d.AlignmentType.LEFT, C=d.AlignmentType.CENTER, R=d.AlignmentType.RIGHT;

// ---------- title block (single column) ----------
const title=[
 new d.Paragraph({alignment:C,spacing:{before:0,after:100,line:250,lineRule:'auto'},children:[new d.TextRun({font:FONT,size:40,text:'Face Verification and Open-Set Identification Using ArcFace-Based Deep Face Representations on the Labeled Faces in the Wild Dataset'})]}),
 new d.Paragraph({alignment:C,spacing:{before:60,after:0},children:[new d.TextRun({font:FONT,size:22,text:'Md. Sadman Al Islam Shabab'})]}),
 new d.Paragraph({alignment:C,spacing:{before:0,after:0},children:[new d.TextRun({font:FONT,size:18,italics:true,text:'Student ID: 0242310005101104'})]}),
 new d.Paragraph({alignment:C,spacing:{before:0,after:0},children:[new d.TextRun({font:FONT,size:18,italics:true,text:'Department of Computer Science and Engineering, [University name — to be confirmed]'})]}),
 new d.Paragraph({alignment:C,spacing:{before:0,after:0},children:[new d.TextRun({font:FONT,size:18,italics:true,text:'CSE437 Computer Vision, Project 4 (LFW component)'})]}),
 new d.Paragraph({alignment:C,spacing:{before:0,after:140},children:[new d.TextRun({font:FONT,size:18,text:'shabab23105101104@diu.edu.bd'})]}),
];

// ---------- references ----------
const refParas=[];
order.forEach((k,i)=>{
  refParas.push(new d.Paragraph({alignment:d.AlignmentType.LEFT,indent:{left:320,hanging:320},spacing:{before:0,after:30,line:240,lineRule:'auto'},
    tabStops:[{type:d.TabStopType.LEFT,position:320}],
    children:[new d.TextRun({font:FONT,size:16,text:`[${i+1}]\t`}),...runs(REFS[k],{size:16})]}));
});
const unused=Object.keys(REFS).filter(k=>!order.includes(k)); if(unused.length) console.warn('UNUSED REFS:',unused);

// ---------- appendix ----------
const cases=[
['1','Andre_Agassi_0002','0/2','True Haar miss; second SCRFD box ambiguous (blurred spectators)'],
['2','Andy_Roddick_0010','0/1','True Haar miss (cap, clear face)'],
['3','Ben_Curtis_0001','0/2','True Haar miss (visor); second genuine face (left)'],
['4','Billy_Andrade_0001','0/1','True Haar miss (cap)'],
['5','Brandon_Webb_0001','0/1','True Haar miss (cap, raised arm)'],
['6','Brian_Lara_0001','0/1','True Haar miss (head turned, tilted); partial person at edge'],
['7','Brian_Schneider_0001','0/1','True Haar miss (batting helmet)'],
['8','Buddy_Ryan_0001','0/1','True Haar miss (glasses, slight rotation)'],
['9','Charles_Mathews_0002','0/2','True Haar miss; second genuine person (left)'],
['10','Christina_Aguilera_0001','0/1','True Haar miss (beret, tilted head)'],
['11','Abdel_Aziz_Al-Hakim_0001','2/3','Several genuine people'],
['12','Abdel_Nasser_Assidi_0001','2/3','Several genuine people'],
['13','Abdullah_Gul_0006','2/2','Two genuine people (man behind, left)'],
['14','Abid_Hamid_Mahmud_Al-Tikriti_0001','2/1','One visible face; extra Haar box probable duplicate/false (unconfirmed)'],
['15','Abner_Martinez_0001','2/1','One visible face; extra Haar box probable duplicate/false (unconfirmed)'],
['16','Adam_Sandler_0003','2/1','One visible face; extra Haar box probable duplicate/false (unconfirmed)'],
['17','Adrien_Brody_0002','2/2','Several genuine people'],
['18','Ahmed_Qureia_0001','2/2','Several people (secondary faces partly visible)'],
['19','Ahmet_Demir_0001','2/4','Several genuine people (crowd)'],
['20','Aishwarya_Rai_0001','2/2','Several genuine people'],
['21','Abdel_Aziz_Al-Hakim_0001','2/3','Same image as case 11; several genuine people'],
['22','Abdel_Nasser_Assidi_0001','2/3','Same image as case 12; several genuine people'],
['23','Abdel_Nasser_Assidi_0002','1/2','Genuine second person (right)'],
['24','Abdullah_Gul_0006','2/2','Same image as case 13'],
['25','Abdullah_Gul_0008','1/4','Crowd of genuine faces behind subject'],
['26','Abdullah_Gul_0009','1/2','Genuine bystanders'],
['27','Abdullah_al-Attiyah_0002','1/3','Genuine bystanders (left and right)'],
['28','Abid_Hamid_Mahmud_Al-Tikriti_0003','1/2','Ambiguous: secondary face partly visible'],
['29','Abraham_Foxman_0001','1/2','Genuine bystanders'],
['30','Adam_Mair_0001','1/2','Ambiguous: secondary faces partly hidden (helmet cages)'],
];
const appx=[
 new d.Paragraph({heading:d.HeadingLevel.HEADING_1,alignment:C,keepNext:true,spacing:{before:140,after:60,line:250,lineRule:'auto'},children:[new d.TextRun({font:FONT,size:20,smallCaps:true,text:'Appendix: Detector Failure Candidates'})]}),
 new d.Paragraph({alignment:d.AlignmentType.JUSTIFIED,indent:{firstLine:200},spacing:{before:0,after:60,line:250,lineRule:'auto'},children:runs(`${T('appx')} lists all 30 candidates with logged detection counts (Haar/SCRFD) and the visual assessment described in Section VIII. Cases 1–10 are Haar missed faces, 11–20 Haar multiple detections and 21–30 SCRFD multiple detections.`,{size:20})}),
 ...table('appx','Detector failure candidates and visual assessment',['#','Image (LFW identity_index)','H/S','Assessment'],cases,{widths:[300,1560,420,2760],align:[C,L,C,L],size:13}),
];

const refHead=new d.Paragraph({heading:d.HeadingLevel.HEADING_1,alignment:C,keepNext:true,spacing:{before:140,after:60,line:250,lineRule:'auto'},children:[new d.TextRun({font:FONT,size:20,smallCaps:true,text:'References'})]});

const pageProps={page:{size:{width:12240,height:15840},margin:{top:1080,bottom:1440,left:900,right:900,header:500,footer:500}}};
const doc=new d.Document({
  creator:'Md. Sadman Al Islam Shabab', title:'Face Verification and Open-Set Identification on LFW',
  styles:{default:{document:{run:{font:FONT,size:20}}},
    paragraphStyles:[
     {id:'Heading1',name:'Heading 1',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:FONT,size:20,smallCaps:true},paragraph:{spacing:{before:140,after:60},keepNext:true,outlineLevel:0}},
     {id:'Heading2',name:'Heading 2',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:FONT,size:20,italics:true},paragraph:{spacing:{before:80,after:40},keepNext:true,outlineLevel:1}}]},
  numbering:{config:[{reference:'bul',levels:[{level:0,format:d.LevelFormat.BULLET,text:'•',alignment:d.AlignmentType.LEFT,style:{paragraph:{indent:{left:360,hanging:240}}}}]}]},
  sections:[
   {properties:{...pageProps,column:{count:1}},children:title},
   {properties:{...pageProps,type:d.SectionType.CONTINUOUS,column:{count:2,space:360,equalWidth:true}},
    footers:{default:new d.Footer({children:[new d.Paragraph({alignment:C,children:[new d.TextRun({font:FONT,size:16,children:[d.PageNumber.CURRENT]})]})]})},
    children:[...kids,...appx,refHead,...refParas]}
  ]});
d.Packer.toBuffer(doc).then(b=>{fs.writeFileSync(process.env.EQ_MODE==='img'?'pdfvariant.docx':'IEEE_LFW_Report.docx',b);console.log('written',b.length,'refs',order.length);});
