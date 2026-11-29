"""Independent Figure 6 model check using source-series and facility holdouts.

Run with the project-local scikit-learn environment. No training rows are used
for tuning a model on the held-out series. Results are feasibility estimates.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent / 'pydeps'))

import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import ConstantKernel, Matern, WhiteKernel
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, SplineTransformer
from sklearn.linear_model import Ridge

ROOT = Path(r'F:\NR ML')
OUT = ROOT / 'outputs' / 'model_check_v2'
OUT.mkdir(parents=True, exist_ok=True)
data = pd.read_csv(ROOT / 'cleaned_dataset' / 'sfr_swelling_analysis_v1.csv')
data = data.loc[data.figure.isin(['6A', '6B']) & data.measurement.eq('volume_change_pct')].copy()
assert len(data) == 176 and data.source_file.nunique() == 8
assert data[['dose_dpa','y_value','material','figure','facility','source_file']].notna().all().all()
data['series'] = data.source_file

cols = ['dose_dpa','material','figure','facility']
def design(df):
    return df[cols]

def spline_model(context):
    parts=[('dose',SplineTransformer(n_knots=5,degree=3,extrapolation='linear'),['dose_dpa'])]
    if context:
        parts.append(('context',OneHotEncoder(handle_unknown='ignore'),['material','figure','facility']))
    return make_pipeline(ColumnTransformer(parts), Ridge(alpha=10.0))

def numerical(df):
    return np.column_stack([
        df.dose_dpa.to_numpy(float),
        df.material.eq('D9').to_numpy(float),
        df.figure.eq('6B').to_numpy(float),
        df.facility.eq('FFTF').to_numpy(float),
    ])

def phys(p,dose):
    return p[1]*np.maximum(dose-p[0],0.)

class PhysicsGP:
    def fit(self,train):
        self.params={}
        for key,g in train.groupby(['material','figure']):
            x=g.dose_dpa.to_numpy(float); y=g.y_value.to_numpy(float)
            fits=[least_squares(lambda p:phys(p,x)-y,[d0,.1],bounds=([0.,0.],[120.,5.]))
                  for d0 in (10.,30.,50.)]
            self.params[key]=min(fits,key=lambda f:f.cost).x
        residual=train.y_value.to_numpy(float)-self.mean(train)
        # Fixed scale chosen before evaluation; categorical values are separated.
        x=numerical(train)/np.array([30.,1/3,1/3,1/3])
        kernel=ConstantKernel(2.0**2,constant_value_bounds='fixed')*Matern(length_scale=1.0,length_scale_bounds='fixed',nu=1.5)+WhiteKernel(noise_level=.5**2,noise_level_bounds='fixed')
        self.gp=GaussianProcessRegressor(kernel=kernel,optimizer=None,normalize_y=False,random_state=42)
        self.gp.fit(x,residual)
        return self
    def mean(self,df):
        return np.array([phys(self.params[(r.material,r.figure)],r.dose_dpa) for r in df.itertuples()],float)
    def predict(self,test):
        x=numerical(test)/np.array([30.,1/3,1/3,1/3])
        correction,sd=self.gp.predict(x,return_std=True)
        return self.mean(test)+correction,sd

def fit_predict(name,train,test):
    if name == 'training_median':
        model=DummyRegressor(strategy='median')
        model.fit(design(train),train.y_value)
        return model.predict(design(test)),None
    if name == 'training_mean':
        model=DummyRegressor(strategy='mean')
        model.fit(design(train),train.y_value)
        return model.predict(design(test)),None
    if name in ('dose_spline','dose_context_spline'):
        model=spline_model(name=='dose_context_spline')
        model.fit(design(train),train.y_value)
        return model.predict(design(test)),None
    if name == 'random_forest':
        model=RandomForestRegressor(n_estimators=400,min_samples_leaf=3,random_state=42,n_jobs=-1)
        model.fit(numerical(train),train.y_value)
        return model.predict(numerical(test)),None
    if name == 'gradient_boosting':
        model=GradientBoostingRegressor(random_state=42)
        model.fit(numerical(train),train.y_value)
        return model.predict(numerical(test)),None
    if name == 'physics_gp':
        return PhysicsGP().fit(train).predict(test)
    raise KeyError(name)

models=['training_median','training_mean','dose_spline','dose_context_spline','random_forest','gradient_boosting','physics_gp']
records=[]
def evaluate(data,scheme):
    if scheme=='leave_one_series_out':
        splits=[(g,data[data.series.ne(g)],data[data.series.eq(g)]) for g in sorted(data.series.unique())]
    elif scheme=='facility_transfer':
        splits=[(f'{a}_to_{b}',data[data.facility.eq(a)],data[data.facility.eq(b)]) for a,b in [('FBTR','FFTF'),('FFTF','FBTR')]]
    else: raise KeyError(scheme)
    for split,train,test in splits:
        assert set(train.source_file).isdisjoint(set(test.source_file))
        for model in models:
            pred,sd=fit_predict(model,train,test)
            for r,p,s in zip(test.itertuples(),pred,sd if sd is not None else [np.nan]*len(test)):
                records.append(dict(scheme=scheme,split=split,model=model,point_id=r.point_id,
                                    source_file=r.source_file,figure=r.figure,material=r.material,facility=r.facility,
                                    dose_dpa=r.dose_dpa,observed=r.y_value,predicted=float(p),predictive_sd=float(s),
                                    negative_y_review=bool(r.negative_y_review)))

evaluate(data,'leave_one_series_out')
evaluate(data,'facility_transfer')
p=pd.DataFrame(records)
p.to_csv(OUT/'predictions.csv',index=False)

def metrics(g):
    e=g.predicted.to_numpy()-g.observed.to_numpy()
    result=dict(points=len(g),mae=float(np.mean(np.abs(e))),rmse=float(np.sqrt(np.mean(e*e))),
                bias=float(np.mean(e)),worst_absolute_error=float(np.max(np.abs(e))))
    if g.predictive_sd.notna().all():
        lo=g.predicted-1.645*g.predictive_sd;hi=g.predicted+1.645*g.predictive_sd
        result['nominal_90_coverage']=float(((g.observed>=lo)&(g.observed<=hi)).mean())
    return result

def grouped_metrics(frame, keys):
    return pd.DataFrame([{**dict(zip(keys,key if isinstance(key,tuple) else (key,))),**metrics(g)}
                         for key,g in frame.groupby(keys)])

fold=grouped_metrics(p[p.scheme.eq('leave_one_series_out')],['model','split'])
fold.to_csv(OUT/'leave_one_series_out_metrics.csv',index=False)
summary=fold.groupby('model').agg(mean_series_mae=('mae','mean'),worst_series_mae=('mae','max'),mean_series_rmse=('rmse','mean')).reset_index().sort_values('mean_series_mae')
summary.to_csv(OUT/'model_summary.csv',index=False)
transfer=grouped_metrics(p[p.scheme.eq('facility_transfer')],['split','model'])
transfer.to_csv(OUT/'facility_transfer_metrics.csv',index=False)
subgroup=grouped_metrics(p[p.scheme.eq('facility_transfer')],['split','model','material','figure'])
subgroup.to_csv(OUT/'facility_transfer_subgroups.csv',index=False)

# Sensitivity: evaluate the already-fitted leave-one-series-out predictions after
# removing flagged negative test rows, then separately refit each fold without
# flagged negative training or test rows.
sens=[]
for dataset_name,subset in [('all',data),('exclude_negative',data[~data.negative_y_review].copy())]:
    for split in sorted(subset.series.unique()):
        tr=subset[subset.series.ne(split)];te=subset[subset.series.eq(split)]
        for model in models:
            pred,_=fit_predict(model,tr,te)
            e=np.asarray(pred)-te.y_value.to_numpy()
            sens.append(dict(dataset=dataset_name,split=split,model=model,points=len(te),mae=float(np.mean(np.abs(e)))))
pd.DataFrame(sens).to_csv(OUT/'negative_value_sensitivity.csv',index=False)

print('Figure 6 rows',len(data),'series',data.series.nunique(),'negative',int(data.negative_y_review.sum()))
print('\nLeave one series out, mean series MAE:')
print(summary.to_string(index=False,float_format=lambda x:f'{x:.3f}'))
print('\nFacility transfer:')
print(transfer[['split','model','points','mae','rmse','nominal_90_coverage']].to_string(index=False,float_format=lambda x:f'{x:.3f}'))
print('\nWrote',OUT)
