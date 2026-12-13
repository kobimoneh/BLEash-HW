import math, json
from shapely.geometry import Point, Polygon
from shapely import affinity
from shapely.ops import unary_union
def ellipse(cx,cy,rx,ry,n=200):
    return Polygon([(cx+rx*math.cos(2*math.pi*i/n), cy+ry*math.sin(2*math.pi*i/n)) for i in range(n)])
head=ellipse(0,0,26,25)
def ear(s):
    tri=Polygon([(s*7,21),(s*24,12),(s*20.5,30)])
    return tri.buffer(4,join_style=1).buffer(-4,join_style=1).buffer(2.2,join_style=1)
bowc=(9.0,29.0)
lobeA=affinity.rotate(ellipse(bowc[0]-5.6,bowc[1]+0.8,5.8,4.2),25,origin=(bowc[0]-5.6,bowc[1]+0.8))
lobeB=affinity.rotate(ellipse(bowc[0]+5.6,bowc[1]+0.8,5.8,4.2),-25,origin=(bowc[0]+5.6,bowc[1]+0.8))
knot=ellipse(bowc[0],bowc[1],2.4,2.6)
shape=unary_union([head,ear(-1),ear(1),lobeA,lobeB,knot]).buffer(0.6,join_style=1).buffer(-0.6,join_style=1).simplify(0.02)
json.dump(list(shape.exterior.coords),open('outline.json','w'))
print([round(b,2) for b in shape.bounds], round(shape.area))
