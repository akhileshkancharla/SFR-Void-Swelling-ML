import pandas as pd
from pathlib import Path

root=Path(r"F:\NR ML\research\open_datasets")
k=pd.read_csv(root/'korotaev_dataset.csv',encoding='latin1')
h=pd.read_excel(root/'huang_full_dataset.xlsx')
v=pd.read_excel(root/'huang_external_validation.xlsx')

def show(name, d, target, dose, temp, source, material):
    print('\n',name,'rows',len(d),'exact_duplicates',d.duplicated().sum())
    for c in (target,dose,temp,source,material):
        s=d[c]
        print(c,'non-null',s.notna().sum(),'distinct',s.nunique(), 'top',s.astype(str).value_counts().head(8).to_dict())
    print('numeric target',pd.to_numeric(d[target],errors='coerce').describe().to_dict())
    print('numeric dose',pd.to_numeric(d[dose],errors='coerce').describe().to_dict())
    print('numeric temp',pd.to_numeric(d[temp],errors='coerce').describe().to_dict())

show('Korotaev',k,'swelling','dose','temperature','DOI','Model')
show('Huang full',h,'swelling rate(%)','irradiation fluence(1022n/cm2)','temperature (℃）','参考文献','material')
show('Huang validation',v,'swelling rate(%)','irradiation fluence(1022n/cm2)','temperature (℃）','参考文献','material')
print('\nKorotaev reactor counts:',k.reactor.value_counts(dropna=False).to_dict())
print('Korotaev DOI count:',k.DOI.nunique())
print('Korotaev DOI examples:',k.DOI.dropna().unique()[:20])
print('Korotaev 316/D9:',k.Model.astype(str).str.contains('316|D9',case=False).sum())
print('Huang validation exact rows in full:',v.merge(h,how='inner').shape[0])
print('Huang source count:',h['参考文献'].nunique())
