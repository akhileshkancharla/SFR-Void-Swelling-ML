import fs from 'node:fs/promises';
import { Presentation, PresentationFile } from 'file:///C:/Users/Hindu/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';

const out='F:/NR ML/outputs/SFR_void_swelling_IGCAR_pitch.pptx';
const pres=Presentation.create({slideSize:{width:1280,height:720}});
function txt(slide,text,x,y,w,h,size=24,bold=false,color='#1d2630'){
  const s=slide.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});
  s.text=text;s.text.style={fontFamily:'Arial',fontSize:size,bold,color};return s;
}
function base(title,num){
  const s=pres.slides.add();s.background.fill='#FFFFFF';
  txt(s,title,72,54,1136,76,38,true,'#17324d');
  txt(s,`SFR VOID SWELLING  |  ${num} / 3`,72,665,900,24,14,false,'#687786');
  return s;
}

let s=base('Published data now supports a testable pilot',1);
txt(s,'228',72,174,270,100,70,true,'#17324d');
txt(s,'traceable swelling-related points',72,270,350,75,25,false);
txt(s,'176',475,174,270,100,70,true,'#17324d');
txt(s,'Figure 6 volume-change points across 8 series',475,270,340,100,25,false);
txt(s,'8',900,174,250,100,70,true,'#17324d');
txt(s,'points with exact dose and temperature',900,270,310,100,25,false);
txt(s,'16 small negative digitized values remain flagged. Original studies and specimen-level conditions still need verification.',72,470,1080,115,25,false);
txt(s,'Source: cleaned_dataset/sfr_swelling_analysis_v1.csv; Reddy et al. 2022, DOI 10.1520/MPC20200208.',72,610,1110,38,14,false,'#687786');

s=base('Held-out performance improves, but transfer varies',2);
txt(s,'Leave one Figure 6 series out',72,163,530,40,27,true);
txt(s,'2.39',72,225,240,90,64,true,'#18715c');
txt(s,'mean series MAE',72,311,350,34,20,false);
txt(s,'Dose and context spline',72,355,440,37,22,false);
txt(s,'3.26',630,225,240,90,64,true,'#6c7680');
txt(s,'mean series MAE',630,311,350,34,20,false);
txt(s,'Training median baseline',630,355,440,37,22,false);
txt(s,'Cross-facility RMSE (percentage points)',72,445,750,36,26,true);
txt(s,'FFTF to FBTR: 2.79 model vs 3.63 mean baseline',72,495,1080,35,23,false);
txt(s,'FBTR to FFTF: 4.97 model vs 5.28 mean baseline',72,540,1080,35,23,false);
txt(s,'Eight source series only. Results are feasibility estimates, not operational accuracy.',72,605,1110,35,16,false,'#687786');

s=base('An independent IGCAR test is the next step',3);
txt(s,'Largest observed gap',72,155,510,38,26,true);
txt(s,'D9 in Figure 6B: 5.50 mean absolute error when trained on FBTR and tested on FFTF. The largest point error is 17.69 percentage points.',72,210,1100,120,27,false);
txt(s,'Proposed data request',72,365,510,38,26,true);
txt(s,'A small governed set with exact dose and temperature, alloy heat chemistry, processing history, component type, measurement method, uncertainty and specimen identifiers.',72,420,1100,120,26,false);
txt(s,'IGCAR can hold the data in its approved environment. We can bring a frozen workflow and report model, baseline and uncertainty results by material and condition.',72,560,1100,75,20,false,'#3b4b5a');

await fs.mkdir('F:/NR ML/work/pitch_render',{recursive:true});
for(let i=0;i<pres.slides.items.length;i++){
  const png=await pres.export({slide:pres.slides.items[i],format:'png',scale:1});
  await fs.writeFile(`F:/NR ML/work/pitch_render/slide-${i+1}.png`,new Uint8Array(await png.arrayBuffer()));
}
await (await PresentationFile.exportPptx(pres)).save(out);
console.log(out);
