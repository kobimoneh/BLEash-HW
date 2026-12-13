# BLEash cat Buzzer board outline (original design: round head + two pointed ears).
# EasyEDA coords (mm, y up); ears are at -Y (antenna end) so the face reads upright when the board is turned 180 deg.
import math, json, sys
from shapely.geometry import Polygon
from shapely.ops import unary_union
def ellipse(cx,cy,rx,ry,n=200):
    return Polygon([(cx+rx*math.cos(2*math.pi*i/n), cy+ry*math.sin(2*math.pi*i/n)) for i in range(n)])
head=ellipse(0,0,26,25)
def ear(s):  # s=+1 right, -1 left, drawn upright (y up) then flipped
    tri=Polygon([(s*7,21),(s*24,12),(s*20.5,30)])
    return tri.buffer(4,join_style=1).buffer(-4,join_style=1).buffer(2.2,join_style=1)
up=unary_union([head,ear(-1),ear(1)]).buffer(0.6,join_style=1).buffer(-0.6,join_style=1).simplify(0.02)
pts=[(x,-y) for x,y in up.exterior.coords]
P=Polygon(pts)
if __name__=='__main__':
    import ezdxf
    d=ezdxf.new('R2000'); d.units=ezdxf.units.MM; d.layers.add('OUTLINE')
    d.modelspace().add_lwpolyline(pts[:-1],close=True,dxfattribs={'layer':'OUTLINE'})
    d.saveas(sys.argv[1] if len(sys.argv)>1 else 'buzzer_cat_outline.dxf')
    print([round(b,2) for b in P.bounds], round(P.area))
