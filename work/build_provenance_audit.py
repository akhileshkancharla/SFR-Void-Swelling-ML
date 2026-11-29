from pathlib import Path
import pandas as pd

root=Path(r'F:\NR ML')
d=pd.read_csv(root/'cleaned_dataset'/'sfr_swelling_analysis_v1.csv')
d=d[d.figure.isin(['6A','6B']) & d.measurement.eq('volume_change_pct')]
refs={
    'FFTF':('Review Figure 6 cites reference 34: Makenas, Chastain and Gneiting, Dimensional Changes in FFTF Austenitic Cladding and Ducts, ANS 1990.',
            'https://www.osti.gov/servlets/purl/1842520'),
    'FBTR':('Review Figure 6 cites references 32 and 35: Joseph et al., IAEA-CN-199/229, 2013/2015; Karthik et al., Journal of Nuclear Materials 439 (2013), DOI 10.1016/j.jnucmat.2012.06.006.',
            'https://www-pub.iaea.org/MTCD/Publications/PDF/SupplementaryMaterials/P1665CD/Track5_Fuels.pdf | https://doi.org/10.1016/j.jnucmat.2012.06.006')
}
rows=[]
for file,g in d.groupby('source_file'):
    fac=g.facility.iloc[0]
    rows.append(dict(source_file=file,figure=g.figure.iloc[0],material=g.material.iloc[0],facility=fac,
                     digitized_points=len(g),review_figure_checked=True,review_citation_identified=True,
                     candidate_original_source=refs[fac][0],source_links=refs[fac][1],original_measurements_pointwise_verified=False,
                     status='published_review_plot_only'))
out=pd.DataFrame(rows)
assert len(out)==8 and out.digitized_points.sum()==176
path=root/'outputs'/'figure6_source_provenance_audit.csv'
out.to_csv(path,index=False)
print(path)
