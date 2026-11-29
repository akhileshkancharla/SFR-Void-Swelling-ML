from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = r'F:\NR ML\outputs\SFR_void_swelling_results_brief.docx'
d = Document()
sec = d.sections[0]
sec.top_margin = Inches(.7)
sec.bottom_margin = Inches(.65)
sec.left_margin = Inches(.8)
sec.right_margin = Inches(.8)
styles = d.styles
styles['Normal'].font.name = 'Aptos'
styles['Normal'].font.size = Pt(10.5)
styles['Normal'].paragraph_format.space_after = Pt(6)
for name,size in [('Title',20),('Heading 1',12)]:
    s=styles[name]; s.font.name='Aptos Display'; s.font.size=Pt(size); s.font.bold=True; s.font.color.rgb=RGBColor(0,0,0)
    s.paragraph_format.space_before=Pt(10); s.paragraph_format.space_after=Pt(5)

d.add_paragraph('SFR Void Swelling Feasibility Results', 'Title')
p=d.add_paragraph('Published figure data  |  8 October 2026')
p.runs[0].font.color.rgb=RGBColor(80,80,80)
d.add_paragraph('We digitized published swelling figures and tested whether a simple dose and context model can predict a held-out source series. The pilot shows a measurable improvement over a constant baseline, but transfer between facilities remains uneven. We recommend a controlled validation study with IGCAR before claiming predictive use for cladding decisions.')

d.add_paragraph('Data available now', 'Heading 1')
d.add_paragraph('The cleaned dataset has 228 traceable points from 15 swelling-related source files. Figure 6 provides 176 net volume-change points in eight material, facility and temperature-band series. Sixteen slightly negative values remain flagged and unchanged. Only eight points in the full set have both exact dose and temperature. The source review was digitized from Reddy et al. (2022); the original studies have not yet been verified.')

d.add_paragraph('Held-out test results', 'Heading 1')
t=d.add_table(rows=1, cols=3)
t.alignment=WD_TABLE_ALIGNMENT.CENTER
t.style='Table Grid'
for c,txt in zip(t.rows[0].cells,['Test','Best model','Comparator']): c.text=txt
for row in [
    ('Leave one Figure 6 series out','2.39 mean series MAE, dose and context spline','3.26 mean series MAE, training median'),
    ('Train FFTF, test FBTR','2.79 RMSE, dose and context spline','3.63 RMSE, training average'),
    ('Train FBTR, test FFTF','4.97 RMSE, dose spline','5.28 RMSE, training average'),
]:
    cells=t.add_row().cells
    for c,txt in zip(cells,row): c.text=txt
for row in t.rows:
    for cell in row.cells:
        cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        tcPr=cell._tc.get_or_add_tcPr(); mar=OxmlElement('w:tcMar')
        for side in ('top','left','bottom','right'):
            e=OxmlElement('w:'+side); e.set(qn('w:w'),'90'); e.set(qn('w:type'),'dxa'); mar.append(e)
        tcPr.append(mar)
for cell in t.rows[0].cells:
    sh=OxmlElement('w:shd'); sh.set(qn('w:fill'),'DDE8F0'); cell._tc.get_or_add_tcPr().append(sh)
    for run in cell.paragraphs[0].runs: run.bold=True
d.add_paragraph('MAE and RMSE are percentage points of net volume change. The held-out series comparison is an average across eight series. The two facility tests use different test sets and must not be compared as if they were the same experiment.')

d.add_paragraph('What the errors reveal', 'Heading 1')
d.add_paragraph('The dose and context model reduced mean series MAE by 26.7% against the median baseline. Transfer is weaker in the reverse direction: FBTR to FFTF improved RMSE by only 5.9% with the best dose spline. The D9 Figure 6B subgroup is the clearest gap. Its MAE was 5.50 when training on FBTR and testing on FFTF, with a largest point error of 17.69. This is a reason to obtain more complete conditions, not evidence that a more complex algorithm alone will solve the problem.')

d.add_paragraph('Proposed IGCAR collaboration', 'Heading 1')
d.add_paragraph('Request a small, governed validation set with specimen-level dose and temperature, alloy heat chemistry, processing history, component type, measurement method, uncertainty and source identifiers. Keep the set independent of the published digitized figures. IGCAR can retain data within its approved environment while we provide the frozen analysis workflow and evaluation protocol. Compare model and baseline errors by material and condition, and report uncertainty coverage before any broader data request.')

d.add_paragraph('Current limits', 'Heading 1')
d.add_paragraph('These are digitized review-figure points, not independent operating records. Figure 6 temperature values are ranges, and net volume change is not necessarily void swelling alone. There are only eight source series for cross-series validation. The 16 negative values still need source review. No deployment or safety decision should rely on this pilot.')

p=d.add_paragraph('Sources: Reddy et al., Core Materials for SFRs Past to Present and Future Prospects, 2022, DOI 10.1520/MPC20200208; project cleaned dataset v1; Fabric notebook 02_figure6_ml_feasibility results supplied 8 October 2026.')
p.runs[0].font.size=Pt(8)
p.runs[0].font.color.rgb=RGBColor(90,90,90)
d.save(OUT)
print(OUT)
