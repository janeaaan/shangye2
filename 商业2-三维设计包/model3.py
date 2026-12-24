import json
exec(open('opt.py',encoding='utf8').read().split('lot=Polygon')[0])
L=[];R=[];B=[]
def p(x,y):return [round((x+off)*1000),round((33-y)*1000)]
def wall(x,y,X,Y,*ops,t=200):
 a=p(x,y);b=p(X,Y)
 W=dict(a=a,b=b,t=t,bearing=False,openings=[])
 L.append(W)
 for s,e,k,*into in ops:
  f=lambda z:p(z,0)[0] if y==Y else p(0,z)[1] if x==X else round(z*1000)
  i,j=f(s),f(e)
  q=dict(type=k,**{'from':min(i,j)},to=max(i,j))
  if into:q.update(hinge='from' if i<j else 'to',into=p(*into))
  W['openings'].append(q)
def room(x,y,n):R.append(dict(at=p(x,y),name=n))
def obj(k,x,y,r=0,**kw):B.append(dict(key=k,at=p(x,y),rot=r,**kw))
def core(x,y,X,Y,n,side,op):
 for i,z in enumerate([(x,y,X,y),(X,y,X,Y),(X,Y,x,Y),(x,Y,x,y)]):
  if y==.125 and (i==0 or (X==15.875 and i==1)):continue
  wall(*z,*([op] if side==i else []),t=250)
 room((x+X)/2,(y+Y)/2,n)
off=0
y=h/(1-run*V.imag/V.real)
H='hole';K='door';T='window'
P=Polygon([(0,0),(16,0),(16,top(16)),(y*run,y)]).buffer(-.125,join_style=2)
def shell(P,ops):
 for (x1,y1),(x2,y2) in zip(P.exterior.coords,list(P.exterior.coords)[1:]):
  i='bottom' if max(y1,y2)<.2 else 'left' if max(x1,x2)<3 else 'right' if min(x1,x2)>15 else 'top'
  wall(x1,y1,x2,y2,*ops.get(i,[]),t=250)
shell(P,dict(bottom=[(2,6.8,T)],left=[(.25,2.83,T)],right=[(6.62,8.42,H)]))
wall((5.45*run+.125/math.cos(math.radians(9))),5.45,9.125,5.45,(7.1,8.3,K,7,4))
L[-1]['flush']='N'
wall(8.1,.125,8.1,2.65,(.55,1.55,K,9,1))
wall(8.1,2.65,9.125,2.65)
wall(8.65*run+.127,8.65,15.875,8.65,(12,13.5,K,12,10))
wall(10.95,8.65,10.95,top(10.95)-.146,(9.35,10.45,K,10,10))
core(9.125,2.675,11.875,5.425,'客梯',2,(9.9,11.1,H))
core(12.125,.125,15.875,6.375,'消防楼梯',2,(14.15,15.45,K,14,5))
for x1,y1,n in [(5,3,'早餐店'),(10.3,1.6,'早餐后厨'),(8,7,'公共走廊'),(9,10,'烘焙后厨'),(13,12,'轻食烘焙')]:room(x1,y1,n)
for x1,y1,r1,width in [(10.7,.55,180,2600),(11.7,1.7,90,1700),(7.95,9.05,180,3100),(10.55,11.4,90,1100)]:obj('island',x1,y1,r1,w=width,d=600)
off=22
P=Polygon([(0,0),(D.real,0),(C.real,C.imag),(0,top(22))]).buffer(-.125,join_style=2)
print(list(P.exterior.coords))
shell(P,dict(bottom=[(.75,5.75,H),(14,16,H),(34.4,38.5,H)],left=[(1,3.5,H),(12.65,15.15,H),(16,18.9,H)],top=[(2.55,4.75,H)],right=[(.25,25.35,H)]))
wall(.125,12.35,21.55,12.35,(10,12,K,10,11))
wall(6.35,.125,6.35,12.35)
wall(21.55,.125,21.55,12.35,(3.5,4.75,K,23,4))
wall(21.55,6.35,29.75,6.35,(25,26.2,K,25,7))
wall(21.55,10.55,29.75,10.55,(27,28.2,K,27,9))
wall(29.75,.125,29.75,10.55,(5.5,7.1,H))
wall(29.75,8.3,31.95,8.3)
wall(*xy(-5.4,-25.6),*xy(-5.4,-.3))
wall(*xy(-5.4,-25.6),*xy(-.125,-25.6))
wall(*xy(-5.4,-.3),*xy(-.125,-.3))
core(30,.125,33.225,3.375,'货梯',2,(31,32.2,H))
core(6.525,20.025,9.275,22.775,'客梯',3,(20.75,22.15,H))
core(9.875,20.725,16.125,24.475,'消防楼梯',0,(10.1,11.25,K,10,22))
for xx,yy,n in [(3,4,'地铁预留'),(14,6,'社区餐厅'),(25,3,'厨房'),(25,8,'储藏室'),(10,14,'公共大厅'),(33,6,'卸货区')]:room(xx,yy,n)
for xx in (8.5,12,16,19.5):
 for yy in (3,6,9):
  obj('diningTable',xx,yy)
  for dx in (-.48,.48):
   for dy in (-.86,.86):obj('chair',xx+dx,yy+dy,180 if dy<0 else 0)
json.dump(dict(name='商业 02 · 一层后厨优化版',height=3600,walls=L,rooms=R,furniture=B,underlay=dict(image='cad.png',mmPerPx=25,x=-5000,y=-7000)),open('design/spec.json','w'))
json.dump([[(complex(x1,y1)-F)/u-1000*O for x1,y1 in []],F.real,F.imag,u.real,u.imag,O.real],open('design/ref.json','w'))


