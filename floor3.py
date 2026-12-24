import json
from PIL import Image,ImageDraw
_,x,y,a,b,w=json.load(open('design/ref.json'))
im=Image.new('RGB',(3600,1900),'white')
d=ImageDraw.Draw(im)
for h,l,t,v,_ in json.load(open('opt_entities.json')):
 if t!='Polyline':continue
 z=[(complex(i-x,j-y)/complex(a,b))-1000*complex(w,6) for i,j in zip(v[::2],v[1::2])]
 pts=[((q.real+5000)/25,(40000-q.imag)/25) for q in z]
 if l=='F1-Wall':d.polygon(pts,'#374451')
 else:d.line(pts,'#488a97',3)
im.save('design/cad.png')
