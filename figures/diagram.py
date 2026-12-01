from math import cos, sin, pi
from itertools import product
title='Two local inverse branches'
subtitle='Q4113'
formula='Subtract the pulls from the sheets'
alt='The lower square is the same coordinate ball under either inverse branch. The upper squares are two disjoint sheets. Pulling back a gradient field from the base gives identical data on them. A potential supported on one sheet distinguishes the two.'
notes=['The lower square is the same coordinate ball', 'under either inverse branch. The upper squares', 'are two disjoint sheets. Pulling back a', 'gradient field from the base gives identical', 'data on them. A potential supported on one', 'sheet distinguishes the two.']
lines=[]
dots=[]
labels=[]
for index, (x, y, z) in enumerate([(0,0,-.65),(-.83,-.16,.73),(.83,.16,.73)]):
    panel=[(x+a,y+b,z) for a,b in [(-.42,-.34),(.42,-.34),(.42,.34),(-.42,.34),(-.42,-.34)]]
    lines.append(("grid" if index==0 else "curve", panel))
    dots.append(("focus" if index==1 else "open",(x,y,z)))
    labels.append((["U","sheet 1","sheet 2"][index],(x,y,z),-22,-35 if index else -18))
    if index:
        lines.append(("axis",[(x,y,z),(0,0,-.65)]))
