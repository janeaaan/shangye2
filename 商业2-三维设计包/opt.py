import sys,math
sys.path.insert(0,'geom')
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
import ezdxf
from ezdxf.enums import TextEntityAlignment as TA
d=ezdxf.new('R2013',setup=True);m=d.modelspace();d.units=4
d.styles.new('CN1',dxfattribs={'font':'simhei.ttf'})
for n,c,w in [('Metro',6,30),('Wall',7,35),('Door',3,18),('Core',4,18),('Label',2,25),('Size',8,15),('Park',5,20),('Note',7,20)]:
 d.layers.add('F1-'+n,color=c,lineweight=w)
def at(n):return dict(layer='F1-'+n)
u=complex(15489.480733,-4009.487076)/16000
def pt(x,y):
 z=o+1000*u*(b+v*complex(x,y));return z.real,z.imag
def line(p,n='Core'):m.add_lwpolyline([pt(*i[:2]) for i in p],dxfattribs=at(n))
def rect(x,y,w,h,n='Core'):line(list(box(x,y,x+w,y+h).exterior.coords),n)
def txt(x,y,s,h=.44,n='Label',r=0):
 m.add_text(s,height=h*1000,rotation=math.degrees(math.atan2((u*v).imag,(u*v).real))+r,dxfattribs=dict(style='CN1',**at(n))).set_placement(pt(x,y),align=TA.MIDDLE_CENTER)
def wall(x,y,X,Y,t=.2):W.append(LineString([(x,y),(X,Y)]).buffer(t/2,cap_style=3))
def door(x,y,l=1.2,k=1,vert=False):
 def p(a,b):return (x+b,y+a) if vert else (x+a,y+b)
 H.append(LineString([p(0,0),p(l,0)]).buffer(.32,cap_style=2))
 if k:
  line([p(0,0),p(0,l*k)],'Door');line([p(l*math.cos(i*math.pi/32),k*l*math.sin(i*math.pi/32)) for i in range(17)],'Door')
def finish():
 g=unary_union(W).intersection(P).difference(unary_union(H))
 for a in getattr(g,'geoms',[g]):
  for j in [a.exterior,*a.interiors]:line(list(j.coords),'Wall')
def shaft(x,y,w,name):
 W.append(box(x-.25,y-.25,x+w+.25,y+w+.25).difference(box(x,y,x+w,y+w)))
 door(x+w/2-.6,y+w+.125,1.2,0)
 for i in [0,w]:line([(x+i,y),(x+w-i,y+w)])
 txt(x+w/2,y+w*.72,name,.36)
def stair(x,y):
 W.append(box(x-.25,y-.25,x+3.75,y+6.25).difference(box(x,y,x+3.5,y+6)))
 door(x+1.9,y+6.125,1.3,-1)
 for i in range(12):line([(x,y+1.35+i*.3),(x+3.5,y+1.35+i*.3)])
 line([(x+1.75,y+1.35),(x+1.75,y+4.65)])
 line([(x+.85,y+4.9),(x+.85,y+1),(x+2.65,y+1),(x+2.65,y+4.8),(x+2.4,y+4.3)])
 txt(x+.95,y+5.38,'消防楼梯',.32)
def start(coords):
 global o,b,v,W,H,P
 o=complex(*coords[0]);b=0;v=1
 P=Polygon([(((complex(*p)-o)/u).real/1000,((complex(*p)-o)/u).imag/1000) for p in coords])
 print(P.bounds);W=[P.difference(P.buffer(-.25))];H=[]
u=complex(math.cos(math.radians(17.6)),-math.sin(math.radians(17.6)))
F=complex(10000,25000)
import cmath
length=84
east=55
A=15*cmath.exp(1j*math.radians(81))
Z=length-A
V=cmath.exp(1j*(cmath.phase(Z)+math.acos((abs(Z)**2+57**2-east**2)/(114*abs(Z)))))
Q=A+57*V
G=(Q-length)/east
T=Q-3j*V
T+=V*((7-((T-Q)/G).imag)/(V/G).imag)
w=(45+6*A.real)/A.imag;end=length+(6*G.real-7)/G.imag
h=T.imag-6+(w-T.real)*V.imag/V.real
def top(x):return h+x*V.imag/V.real
def world(z):
 q=F+1000*u*z;return q.real,q.imag
O=w+6j
run=A.real/A.imag
y=h/(1-run*V.imag/V.real)
start([world(O+p) for p in (0,16,16+1j*top(16),y*(run+1j))])
stair(12.25,.25);shaft(9.25,2.8,2.5,'客梯')
wall(8.1,0,8.1,2.65);wall(0,5.45,8.9,5.45);door(7.1,5.45,1.2,-1)
wall(1.9,8.65,16,8.65);door(12,8.65,1.5)
wall(8.1,2.65,9.15,2.65)
door(8.1,.55,1,1,True)
txt(10.28,1.62,'早餐店后厨',.31)
wall(10.95,8.65,10.95,14.5)
door(10.95,9.35,1.1,-1,True)
txt(8.32,10.17,'轻食烘焙后厨',.31)

rect(9.4,.25,2.6,.6)
txt(10.7,.55,'备餐台',.24)
rect(11.4,.85,.6,1.7)
txt(11.7,1.7,'清洗台',.22,'Label',90)
rect(6.4,8.75,3.1,.6)
txt(7.95,9.05,'操作台',.24)
rect(10.25,10.85,.6,1.1)
txt(10.55,11.4,'清洗台',.22,'Label',90)
door(15.87,6.62,1.8,0,True)
door(2,.125,4.8,0)
H.append(LineString([(.35*run,.35),(2.94*run,2.94)]).buffer(.4,cap_style=2))
rect(2,.025,4.8,.55,'Door')
line([(.35*run,.35),(2.94*run,2.94),(2.94*run+.55,2.94-.55*run),(.35*run+.55,.35-.55*run),(.35*run,.35)],'Door')
txt(4.4,1,'南侧速取口',.32);txt(1.36,1.76,'西侧速取口',.26,'Label',81)
txt(5.4,3.1,'早餐店');txt(13.48,10.68,'轻食简餐＋烘焙店',.31);txt(10.4,7.22,'公共走廊',.36)
finish()
J=O+22
D=end+6j-J;C=T-J
start([world(z) for z in (J,J+D,T,J+1j*top(22))])
W.append(box(9.75,20.6,16.25,24.6).difference(box(10,20.85,16,24.35)))
door(10.1,20.725,1.15,1)
for i in range(12):line([(11.35+.3*i,20.85),(11.35+.3*i,24.35)])
line([(11.35,22.6),(14.65,22.6)])
line([(11.25,21.7),(15.15,21.7),(15.15,23.5),(11.25,23.5),(11.75,23.25)])
txt(10.73,23.45,'消防楼梯',.32,'Label',90)
W.append(box(6.4,19.9,9.4,22.9).difference(box(6.65,20.15,9.15,22.65)))
door(6.525,20.75,1.4,0,True)
line([(6.65,20.15),(9.15,22.65)]);line([(6.65,22.65),(9.15,20.15)])
txt(7.9,22.18,'客梯',.32)
wall(0,12.35,21.55,12.35);wall(6.35,0,6.35,12.35);wall(21.55,0,21.55,12.35)
wall(21.55,6.35,29.75,6.35);wall(29.75,0,29.75,10.55);wall(21.55,10.55,29.75,10.55)
door(10,12.35,2,-1);door(21.55,3.5,1.25,1,True);door(25,6.35,1.2,1);door(27,10.55,1.2,-1)
door(.75,.125,5,0);door(.125,1,2.5,0,True)
rect(.65,4.25,5.2,7.6,'Metro')
for x in [2.25,3.85]:line([(x,4.25),(x,11.85)],'Metro')
for i in range(22):
 yy=4.7+i*.31
 line([(3.85,yy),(5.85,yy)],'Metro')
 if i<5 or i>16:line([(.65,yy),(3.85,yy)],'Metro')
for x,t,k in [(1.45,'下',1),(3.05,'上',-1),(4.85,'下',1)]:
 Y=8+1.7*k
 line([(x,8-1.7*k),(x,Y),(x-.25,Y-.6*k),(x,Y),(x+.25,Y-.6*k)],'Door')
 txt(x,5.05 if x<4 else 3.82,t,.32)
txt(3.25,2.85,'地铁出入口',.55,'Metro');txt(3.25,1.95,'预留 6000 × 12000',.32,'Note')
door(14,.125,2,0);txt(15,.9,'餐厅入口',.32)
door(.12,12.65,2.5,0,True)
shaft(30.1,.25,3,'货梯')
wall(29.75,8.3,31.95,8.3);door(29.75,5.5,1.6,0,True)
door(34.4,.125,4.1,0)
rect(34.65,.25,3.5,8,'Core')
txt(36.4,4.25,'卸货车位  8000 × 3500',.36,'Label',90)
txt(32.15,4.4,'卸货区',.36)
txt(32.15,6.35,'后勤通道',.32,'Label')
txt(14,6.5,'社区餐厅',.68);txt(14,5.4,'用餐区   15000 × 12000',.38,'Size')
txt(25.65,3.5,'厨房');txt(25.65,2.7,'8000 × 6000',.32,'Size');txt(25.65,8.9,'储藏室');txt(25.65,8.1,'8000 × 4000',.32,'Size')
txt(9,13.95,'公共走廊   净宽 3000')
v=-1j;b=complex(-.25,50.1)
rect(31,3.5,3.5,14)
for x in [31.15,32.9]:
 rect(x,3.7,1.45,13.6)
 for y in [4,15.5]:
  for i in range(7):line([(x,y+i*.22),(x+1.45,y+i*.22)])
 s=1 if x<32 else -1
 line([(x+.72,10-s*4),(x+.72,10+s*4),(x+.45,10+s*3.4)])
txt(34.98,10.5,'自动扶梯',.36,'Label',90)
b=0;v=1
def gap(x,y,X,Y):
 H.append(LineString([(x,y),(X,Y)]).buffer(.36,cap_style=2))
def side(y):return (D.real+(C.real-D.real)*y/C.imag,y)

gap(2.3,top(24.3),4.2,top(26.2))
door(.12,16,2.9,0,True)
txt(1.68,17.5,'主入口',.36)
def xy(x,y):
 z=C-G*1j*x+G*y
 return z.real,z.imag
gap(*xy(0,-25.5),*xy(0,-.4))
wall(*xy(-5.4,-25.6),*xy(-5.4,-.4))
wall(*xy(-5.4,-25.6),*xy(0,-25.6))
wall(*xy(-5.4,-.3),*xy(0,-.3));wall(*xy(-5.4,-.3),*xy(-5.4,2))
lot=Polygon([(z.real,z.imag) for z in (0,length,Q,A)])
print(math.degrees(cmath.phase(-V/G)));print(C,D,xy(-5.5,-25.6),xy(-5.5,-.4))
for x in range(10):
 st=Polygon([xy(i,j) for i,j in box(-5.3,-25.45+x*2.5,0,-22.95+x*2.5).exterior.coords])
 assert P.buffer(.001).contains(st)
for g in [box(34.65,.25,38.15,8.25),box(6.4,19.9,9.4,22.9),box(9.75,20.6,16.25,24.6),box(3.25,15.6,17.25,19.1)]:
 print(P.contains(g),g.distance(P.boundary))
finish()
b=C;v=-1j*G
for i in range(10):
 yy=-25.45+i*2.5
 rect(-5.3,yy,5.3,2.5,'Core');txt(-2.65,yy+1.25,'P%02d'%(i+1),.4,'Note')
txt(2.95,-13,'双向车道   净宽 6000',.46,'Note',90)
for xx,k in [(1.5,-1),(4.5,1)]:
 yy=-13+10*k
 line([(xx,-13-10*k),(xx,yy),(xx-.3,yy-k),(xx,yy),(xx+.3,yy-k)],'Door')
line([(6,-25.5),(6,-.4)],'Size')
txt(3,-27,'车辆出入口',.42)
b=0;v=1
o=F
line([(p.real,p.imag) for p in (0,length,Q,A,0)],'Site')
dims=[]
def dim(p,q,off):
 z=(p+q)/2+1j*off*(q-p)/abs(q-p)
 dims.append([world(t) for t in (p,q,z)])
for p,q in [(0,length),(length,Q),(Q,A),(A,0)]:dim(p,q,-2.5)
for p,q in [(O,O+16),(O+16,J),(J,end+6j)]:dim(p,q,-1.6)
for p,q in [(A+25*V,A+V*(25-3j)),(Q-32*G,Q-32*G+7j*G),(40,40+6j),(.52*A,.52*A-3j*A/15)]:dim(p,q,0)
dim(J+6.45+2j,J+21.45+2j,0);dim(J+20+.25j,J+20+12.25j,0)
txt(42,-7,'商业 02    /    一层总平面图',.92,'Note')
for i,t in enumerate(['单位 mm    |    用地四边  57000 / 55000 / 84000 / 15000    左下约 81°  右上约 95.61°','退界   上 3000    右 7000    下 6000    左 3000    |    楼间净距 6000','地铁口为概念预留，梯段示意。左扶梯未布置。沿东侧停车 10 辆，车道净宽 6000。']):
 txt(42,-9-i*1.1,t,.5,'Note')
import json
json.dump(dims,open('optdims.json','w'))
import json
data=[]
for e in m:
 data.append([e.dxf.layer,[float(q) for p in e.vertices() for q in p] if e.dxftype()=='LWPOLYLINE' else [e.dxf.text,*e.dxf.align_point,e.dxf.height,e.dxf.rotation]])
json.dump(data,open('opt.json','w'));print(len(data),len(d.audit().errors))








