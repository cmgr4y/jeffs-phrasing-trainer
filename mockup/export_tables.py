import sys, json
sys.path.insert(0, '/tmp/src')
import jeff_phrasing as J
def conv(o):
    if isinstance(o, dict): return {("null" if k is None else k): conv(v) for k,v in o.items()}
    if isinstance(o, (tuple, list)): return [conv(x) for x in o]
    return o
tables = {k: conv(getattr(J,k)) for k in ["STARTERS","SIMPLE_STARTERS","SIMPLE_PRONOUNS","SIMPLE_STRUCTURES","MIDDLES","STRUCTURE_EXCEPTIONS","STRUCTURES","ENDERS","NON_PHRASE_STROKES"]}
# THERE_SUFFIXES appear inside STARTERS as dict -> fine
json.dump(tables, open('/tmp/work/tables.json','w'), separators=(',',':'))
lefts = list(J.STARTERS.keys()) + sorted({k.rstrip('AO') for k in J.SIMPLE_STARTERS})
lefts = list(dict.fromkeys(lefts))
out = {}
for L in lefts:
  for v1 in ["","A","O","AO"]:
    for st in ["","*"]:
      for v2 in ["","E","U","EU"]:
        for f in ["","F"]:
          for e in J.ENDERS:
            right = f+e
            stroke = L+v1+st+v2+("-" if not (v1 or st or v2) and right else "")+right
            try:
              r = J.lookup([stroke])
            except (KeyError, TypeError, AttributeError):
              continue
            out[stroke] = r
json.dump(out, open('/tmp/work/py_out.json','w'))
print(len(lefts), lefts, len(out), len(J.ENDERS))
