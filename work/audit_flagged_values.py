from pathlib import Path
import pandas as pd
import numpy as np

root=Path(r'F:\NR ML')
d=pd.read_csv(root/'cleaned_dataset'/'sfr_swelling_analysis_v1.csv')
n=d[d.negative_y_review.eq(True)].copy()
cache={}
checks=[]
for r in n.itertuples():
    path=root/'Data DIgitization'/r.source_file
    if path not in cache:
        cache[path]=pd.read_excel(path)
    raw=cache[path].iloc[int(r.source_row)-2,:2]
    xmatch=bool(np.isclose(float(raw.iloc[0]),float(r.x_value),atol=1e-8))
    ymatch=bool(np.isclose(float(raw.iloc[1]),float(r.y_value),atol=1e-8))
    checks.append(dict(point_id=r.point_id,source_file=r.source_file,source_row=r.source_row,
                       figure=r.figure,dose_dpa=r.dose_dpa,y_value=r.y_value,
                       raw_x_match=xmatch,raw_y_match=ymatch,
                       figure_review='near_zero_mark_or_digitization_offset',
                       disposition='retain_flagged_pending_original_study_measurement'))
out=pd.DataFrame(checks)
assert len(out)==16 and out.raw_x_match.all() and out.raw_y_match.all()
path=root/'outputs'/'negative_value_review_verified.csv'
out.to_csv(path,index=False)
print('Wrote',path,'matched',len(out),'of',len(out))
