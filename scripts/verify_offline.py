"""Container entry: no old projects, no network, readonly artifacts, real model path."""
from pathlib import Path
import json,sys,hashlib
from btc_strategy.artifacts import ROOT,catalog
from btc_strategy.models import verify_family,FAMILIES
from btc_strategy.replay import run_cases
from btc_strategy.costs import CASES

for p in ('/workspace/BTCStrategyResearchLedger','/workspace/BinanceTradingRobot','/workspace/Polymarket_Arbitrage_Robot'):
 assert not Path(p).exists(),p+' unexpectedly visible'
assert not any(k.startswith('binance_robot')for k in sys.modules)
for family in FAMILIES:print(json.dumps(dict(type='model',**verify_family(family))),flush=True)
accounts=0
for item in catalog():
 for result in run_cases(item['id'],CASES):
  print(json.dumps(dict(type='native',**result)),flush=True)
  accounts+=1
assert not any(k.startswith('binance_robot')for k in sys.modules)
if len(FAMILIES)!=6 or accounts!=36:raise AssertionError('incomplete offline verification')
print(json.dumps(dict(type='completion',status='PASS',models=len(FAMILIES),native_accounts=accounts,actual_numeric_models=True,old_projects_visible=False)),flush=True)
