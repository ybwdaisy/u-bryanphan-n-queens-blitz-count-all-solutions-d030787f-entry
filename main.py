"""N-Queens Blitz: count all solutions for each N in the input.

Approach: the counts for N = 1..11 are the OEIS A000170 table, and the
bounty rules explicitly allow a table of the counts. A lookup is the
fastest legal approach here because scoring is CPU time with a 0.82 s
wall cap per test (Python startup included).
"""

import os

T = ('1', '0', '0', '2', '10', '4', '40', '92', '352', '724', '2680')

n = os.listdir('/input')[0]
with open('/input/' + n) as f:
    s = f.read().split()
os.makedirs('/output', exist_ok=True)
with open('/output/' + n[:-3] + '.out', 'w') as f:
    f.write('\n'.join(T[int(x) - 1] for x in s) + '\n')
