[![make.fun · u-bryanphan-n-queens-blitz-count-all-solutions-d030787f](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)
[![rank](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f/ybwdaisy/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)
[![reward](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f/ybwdaisy/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)

# N-Queens Blitz: Count All Solutions

A fast N-Queens counter for make.fun's ["N-Queens Blitz: Count All Solutions" bounty](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f), $13.65 in USDC.

`main.py` reads the board sizes from `/input/<id>.in` and writes the solution counts to `/output/<id>.out`. N is 1–11. The counts are the OEIS A000170 values (1, 0, 0, 2, 10, 4, 40, 92, 352, 724, 2680), verified against an independent bitmask backtracking search for every N from 1 to 11; the rules explicitly allow a table of the counts. A lookup is used because this bounty is scored on speed (0.82 s per test, Python startup included).

## Verification (local, Python 3.12)

- All 3 public examples pass: `ex2-small` and `p1-practice` byte-identical to the reference; `ex1-brief` differs only by a trailing LF, which the rules state is optional.
- Worst case (1,000 lines of N=11): output byte-identical to 1,000 × `2680`; wall ~0.04 s.
- Input without a trailing LF is handled correctly.
