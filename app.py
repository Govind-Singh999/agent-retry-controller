"""Bounded exponential retry planner with idempotency checks and error classification."""
import math

def run(data):
    attempts=int(data.get('max_attempts',3)); base=float(data.get('base_seconds',1)); cap=float(data.get('cap_seconds',30))
    if attempts<1 or attempts>20 or not math.isfinite(base) or not math.isfinite(cap) or base<0 or cap<0: raise ValueError('Invalid retry policy')
    result=[]
    for i,event in enumerate(data['events'][:attempts]):
        if event=='success': result.append({'attempt':i+1,'action':'stop_success'});break
        if event not in ('timeout','rate_limit','transient') or data.get('idempotent',False) is not True or i+1==attempts: result.append({'attempt':i+1,'action':'stop_failure'});break
        result.append({'attempt':i+1,'action':'retry','delay_seconds':min(cap,base*2**i)})
    return result

if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__ or 'JSON command line tool')
    parser.add_argument('input',nargs='?',default=str(Path(__file__).with_name('example.json')))
    args=parser.parse_args()
    print(json.dumps(run(json.loads(Path(args.input).read_text(encoding='utf-8'))),indent=2,ensure_ascii=False))
