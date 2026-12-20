# Revision after near-miss check: kept.
# Smallest log timing extractor: sum took=<1-30 digits>ms.
# Regex is case-sensitive, matches embedded mytook=,
# rejects 31 digits, spaces, signs and took=ms.
# Exact int sum handles 30-digit values and big totals.
import os, re
n = os.listdir('/input')[0]
open('/output/' + n[:-2] + 'out', 'w').write(str(sum(map(int, re.findall(r'took=(\d\d{,29})ms', open('/input/' + n).read())))))
