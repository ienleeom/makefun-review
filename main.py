import os, random
random.seed(42)  # deterministic
lines=['Review: waters me like a deadline, apologizes like a poet.', 'Performance: inconsistent hydration, excellent emotional support.', 'Needs improvement: talks to me more than the calendar does.']
line=random.choice(lines)
print(line)
out=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(out,exist_ok=True)
open(os.path.join(out,'entry.txt'),'w',encoding='utf-8').write(line)
