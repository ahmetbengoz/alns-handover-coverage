"""Independent deterministic coverage stress test; not a replay of the archived simulator.
Python 3 standard library only. Run: python coverage_audit.py
"""
from itertools import product
from pathlib import Path
import csv
OUT = Path(__file__).parent

def complete(partial, h):
    return tuple(i % h if x == -1 else x for i, x in enumerate(partial))

def missing(assignment, routes):
    covered = {v for r in routes for v in r}
    return [i for i, v in enumerate(assignment) if v not in covered]

def restore(assignment, routes):
    result = [list(r) for r in routes]
    required = set(assignment)
    covered = {v for r in result for v in r}
    for v in sorted(required - covered):
        r = min(range(len(result)), key=lambda i: (len(result[i]), i))
        result[r].append(v)
    return result

def stress(h, n):
    total = invalid = missed = after_invalid = after_missed = additions = 0
    for partial in product(range(-1,h), repeat=n):
        a = complete(partial, h)
        for mask in range(1 << h):
            route = [[v for v in range(h) if mask & (1<<v) and v % 2 == r] for r in range(2)]
            absent = missing(a,route)
            repaired = restore(a,route)
            left = missing(a,repaired)
            total += 1; invalid += bool(absent); missed += len(absent)
            after_invalid += bool(left); after_missed += len(left)
            added = sum(map(len,repaired))-sum(map(len,route)); additions += added
            assert added == len(set(a)-{v for rr in route for v in rr})
            assert all(old == new[:len(old)] for old,new in zip(route,repaired))
    assert total == (h+1)**n * 2**h
    assert after_invalid == 0 and after_missed == 0
    return dict(handover_sites=h,batches=n,states=total,incomplete_before=invalid,missed_batch_events_before=missed,incomplete_after=after_invalid,missed_batch_events_after=after_missed,added_visits=additions)

def queue_eval(route):
    # Illustrative one-robot queue model, not the archived full simulator.
    ready = {0:1,1:2,2:3,3:4}; serviced = set(); t = 0; wait = 0
    for h in route:
        t += 1
        if h not in serviced:
            wait += max(0,ready[h]-t); t=max(t,ready[h])+4; serviced.add(h)
    if route: t += 1
    return dict(route='-'.join('ABCD'[h] for h in route),makespan=max(4,t),robot_wait=wait,served=len(serviced),unserved=4-len(serviced))

if __name__ == '__main__':
    cases = [(2,3),(2,6),(3,4),(3,6),(4,4),(4,6)]
    rows = [stress(h,n) for h,n in cases]
    with (OUT/'coverage_results.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    examples = [queue_eval([0,1,2,3]), queue_eval([0,3]), queue_eval(restore((0,1,2,3),[[0,3]])[0])]
    with (OUT/'counterexample.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=examples[0]);w.writeheader();w.writerows(examples)
    print(*rows,sep='\n');print(*examples,sep='\n');print('TOTAL',sum(r['states'] for r in rows),sum(r['incomplete_before'] for r in rows),sum(r['incomplete_after'] for r in rows))
