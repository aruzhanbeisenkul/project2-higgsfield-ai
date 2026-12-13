import numpy as np
import pandas as pd
from pathlib import Path

SEED = 20261213
rng = np.random.default_rng(SEED)
n = 2000
# Balanced 2x2 scenario; independently shuffled assignments.
conditions = np.repeat(np.array([[0,0],[0,1],[1,0],[1,1]]), n//4, axis=0)
rng.shuffle(conditions)
complexity, reference = conditions.T
# Overall baseline 1/3: one of three videos judged unusable in a small public review.
# Group effects are assumptions, not observed Higgsfield rates.
p_reject = 1/3 + 0.20*(complexity-0.5) - 0.14*(reference-0.5)
uncapped = rng.geometric(1-p_reject)
attempts = np.minimum(uncapped, 5)
accepted = (uncapped <= 5).astype(int)
# Each completed take costs 35 credits (public 5 s / 720p Seedance 2.5 test).
# Time is not modeled as a measured company KPI.
raw = pd.DataFrame({
    'job_id': [f'J{i:04d}' for i in range(1,n+1)],
    'job_date': (pd.Timestamp('2026-10-01')+pd.to_timedelta(rng.integers(0,61,n),unit='D')).strftime('%Y-%m-%d'),
    'client_type': rng.choice(['agency','in_house_marketing'],n),
    'campaign_type': rng.choice(['product_ad','social_ad','brand_story'],n),
    'prompt_complexity': np.where(complexity==1,'complex','simple'),
    'reference_used': np.where(reference==1,'yes','no'),
    'model': 'Seedance 2.5',
    'duration_seconds': 5,
    'resolution': '720p',
    'credits_per_take': 35,
    'attempts': attempts,
    'first_pass_rework': (attempts>1).astype(int),
    'accepted_within_cap': accepted,
    'total_credits': attempts*35,
    'extra_credits': (attempts-1)*35
})
# Inject known, reproducible data-quality problems for the cleaning demonstration.
raw.loc[rng.choice(n,20,replace=False),'campaign_type'] = None
raw.loc[rng.choice(n,15,replace=False),'prompt_complexity'] = raw['prompt_complexity'].str.upper()+' '
raw = pd.concat([raw,raw.sample(25,random_state=SEED)],ignore_index=True)
raw.to_csv('data_raw.csv',index=False)
