from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

out=r'F:\NR ML\outputs\SFR_void_swelling_results_brief.pdf'
doc=SimpleDocTemplate(out,pagesize=A4,rightMargin=20*mm,leftMargin=20*mm,topMargin=17*mm,bottomMargin=17*mm)
ss=getSampleStyleSheet()
ss.add(ParagraphStyle(name='TitleCustom',fontName='Helvetica-Bold',fontSize=17,leading=21,spaceAfter=9,textColor=colors.HexColor('#17324d')))
ss.add(ParagraphStyle(name='BodyCustom',fontName='Helvetica',fontSize=9.6,leading=14,spaceAfter=7))
ss.add(ParagraphStyle(name='HeadCustom',fontName='Helvetica-Bold',fontSize=11,leading=14,spaceBefore=9,spaceAfter=5,textColor=colors.HexColor('#17324d')))
ss.add(ParagraphStyle(name='FootCustom',fontName='Helvetica',fontSize=7.6,leading=10,textColor=colors.HexColor('#596775')))
P=lambda x,style='BodyCustom':Paragraph(x,ss[style])
story=[P('SFR Void Swelling Feasibility Results','TitleCustom'),P('Published figure data | 8 October 2026','FootCustom'),Spacer(1,6),
P('We digitized published swelling figures and tested whether a simple dose and context model can predict a held-out source series. The pilot improves on a constant baseline, but transfer between facilities remains uneven. We recommend a controlled validation study with IGCAR before claiming predictive use for cladding decisions.'),
P('Data available now','HeadCustom'),
P('The cleaned dataset has <b>228 traceable points</b> from 15 swelling-related source files. Figure 6 provides 176 net volume-change points in eight material, facility and temperature-band series. Only eight points in the full set have both exact dose and temperature. All 16 negative values match their raw spreadsheets and remain flagged. The review plots show points near zero, but the original measurements have not been checked point by point.'),
P('Held-out test results','HeadCustom')]
rows=[['Test','Best model','Comparator'],
['Leave one Figure 6 series out','2.39 mean series MAE\nDose and context spline','3.26 mean series MAE\nTraining median'],
['Train FFTF, test FBTR','2.79 RMSE\nDose and context spline','3.63 RMSE\nTraining average'],
['Train FBTR, test FFTF','4.97 RMSE\nDose spline','5.28 RMSE\nTraining average']]
rows=[[P(str(c).replace('\n','<br/>'),'FootCustom' if i else 'BodyCustom') for c in row] for i,row in enumerate(rows)]
t=Table(rows,colWidths=[47*mm,62*mm,62*mm],repeatRows=1,hAlign='LEFT')
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#DDE8F0')),('GRID',(0,0),(-1,-1),.4,colors.HexColor('#B6C5D1')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
story += [t,Spacer(1,7),P('MAE and RMSE are percentage points of net volume change. The series result averages eight held-out series. The facility tests use different test sets.'),
P('What the errors reveal','HeadCustom'),
P('The Fabric context model reduced mean series MAE by <b>26.7%</b> against the median baseline. In the FBTR-to-FFTF test, the best Fabric dose spline reduced RMSE by only <b>5.9%</b> against the mean baseline. D9 Figure 6B was the clearest gap: MAE <b>5.50</b> and largest point error <b>17.69</b> percentage points. An independent local comparison found no model that dominated both facility directions. All tested models underpredicted high-swelling held-out points on average; the exploratory GP intervals were not calibrated.'),
P('Proposed IGCAR collaboration','HeadCustom'),
P('Request a small governed validation set with specimen-level dose and temperature, alloy heat chemistry, processing history, component type, measurement method, uncertainty and source identifiers. Keep it independent of the published figures. IGCAR can retain data in its approved environment while we provide a frozen workflow and evaluation protocol. Compare model and baseline errors by material and condition, and report uncertainty coverage before any broader request.'),
P('Current limits','HeadCustom'),
P('These are digitized review-figure points, not independent operating records. Figure 6 temperature values are ranges, and net volume change is not necessarily void swelling alone. There are only eight source series for cross-series validation, and Figure 6 draws on several underlying studies that may share experimental context. The negative points and source studies still need original-measurement review. No deployment or safety decision should rely on this pilot.'),
Spacer(1,6),P('Sources: Reddy et al., Core Materials for SFRs Past to Present and Future Prospects, 2022, DOI 10.1520/MPC20200208; cleaned dataset v1; Fabric notebook 02_figure6_ml_feasibility results supplied 8 October 2026.','FootCustom')]
doc.build(story)
print(out)
