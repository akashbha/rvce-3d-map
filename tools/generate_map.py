from pathlib import Path
import json,re
import xml.etree.ElementTree as ET,json,math,pathlib
root=ET.parse(Path(__file__).with_name('rvce.osm'))
nodes={n.get('id'):[round((float(n.get('lon'))-77.5)*108500,1),round((12.9235-float(n.get('lat')))*111000,1)] for n in root.findall('node')}
ways=[]
for way in root.findall('way'):
 t={x.get('k'):x.get('v') for x in way.findall('tag')}
 p=[nodes[n.get('ref')] for n in way.findall('nd')]
 if p: ways.append((t,p))
boundary=next(p for t,p in ways if t.get('name')=='R. V. College of Engineering')
def inside(x,y):
 hit=False
 for (a,b),(c,d) in zip(boundary,boundary[1:]):
  if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a:hit=not hit
 return hit

data={k:[] for k in ('buildings','areas','roads','trees','util','rails','places','dlines','dpts','lanes','info')}
def category(name):
 for pattern,cat in [('hostel','hostel'),('food|canteen|cafe','food'),('medical|health','health'),('sports|gym','sports')]:
  if re.search(pattern,name,re.I):return cat
 return 'academic'
for t,p in ways:
 if not any(inside(*pt) for pt in p):continue
 name=t.get('name','')
 ring=[v for point in (p[:-1] if p[0]==p[-1] else p) for v in point]
 line=[v for point in p for v in point]
 x,z=[sum(q[i] for q in p)/len(p) for i in (0,1)]
 if 'building' in t and len(ring)>=6:
  cat=category(name)
  b=dict(r=[ring],t={'academic':'university','hostel':'dormitory','food':'retail'}.get(cat,'yes') if name else t['building'])
  if name:b.update(n=name,fn=name,sty={'academic':'hallB','hostel':'hall10','food':'oldshop'}.get(cat,'vh'))
  if t.get('building:levels','').isdigit():b['l']=int(t['building:levels'])
  data['buildings'].append(b)
 elif 'highway' in t and t.get('access')!='private':
  data['roads'].append(dict(p=line,t=t['highway'],n=name))
  if name:data['lanes'].append(dict(n=name,x=x,z=z))
 elif p[0]==p[-1] and len(ring)>=6:
  kind=t.get('leisure') or t.get('amenity') or t.get('natural') or t.get('landuse')
  if kind in ['park','pitch','track','water','wood','parking','grass','garden']:
   data['areas'].append(dict(t={'grass':'park','garden':'park'}.get(kind,kind),r=[ring],s=t.get('sport','')))
   if name:data['places'].append(dict(n=name,x=x,z=z,c='sports' if kind=='pitch' else 'civic'))
for node in root.findall('node'):
 x,z=nodes[node.get('id')]
 if not inside(x,z):continue
 t={q.get('k'):q.get('v') for q in node.findall('tag')}
 if t.get('natural')=='tree':data['trees'].append([x,z])
 ut={'atm':'atm','bank':'atm','toilets':'toilets','drinking_water':'water','bicycle_parking':'bikepark','pharmacy':'pharmacy'}.get(t.get('amenity'))
 if ut:data['util'].append(dict(t=ut,x=x,z=z,n=t.get('name','')))
 if t.get('name') and ('amenity'in t or 'shop'in t or 'barrier'in t):data['places'].append(dict(n=t['name'],x=x,z=z,c='food' if t.get('amenity') in ['cafe','restaurant','fast_food','canteen'] else 'civic'))
# Add the visible neighbourhood around the mapped campus without adding arterial roads to pedestrian routing.
limit=475
def flat(points):return [v for p in points for v in p]
def clip_polygon(points):
 for axis,sign in [(0,1),(0,-1),(1,1),(1,-1)]:
  out=[]
  for a,b in zip(points[-1:]+points[:-1],points):
   ai=a[axis]*sign<=limit;bi=b[axis]*sign<=limit
   if ai!=bi:
    ratio=(limit*sign-a[axis])/(b[axis]-a[axis])
    out.append([round(a[i]+ratio*(b[i]-a[i]),1) for i in (0,1)])
   if bi:out.append(b)
  points=out
 return points
for t,p in ways:
 name=t.get('name','')
 near=[q for q in p if max(map(abs,q))<limit]
 if t.get('natural')=='water' and 'Vrishabh' in name:
  shore=clip_polygon(p[:-1])
  if len(shore)>2:data['areas'].append(dict(t='water',r=[flat(shore)]))
 if len(near)<2:continue
 if name=='Mysore Road':
  data['roads'].append(dict(p=flat(near),t='primary',n='Mysuru Road',context=True))
 if t.get('railway')=='subway':data['dlines'].append(dict(t='metro',p=flat(near)))
 if t.get('railway')=='rail':data['rails'].append(flat(near))
 if 'building' in t and not any(inside(*q) for q in p) and len(near)==len(p) and len(p)>3:
  block=dict(t=t['building'],r=[flat(p[:-1])],sol=0)
  if t.get('building:levels','').isdigit():block['l']=int(t['building:levels'])
  data['buildings'].append(block)
 if t.get('leisure')=='swimming_pool' and len(p)>3:data['areas'].append(dict(t='water',r=[flat(p[:-1])]))
for a in data['areas']:
 if a.get('s')=='cricket':a['t']='rvceGround'
 elif a.get('s'):a['t']='pitch:'+a['s']
for pl in data['places']:
 if pl['n']=='Ground parking':pl.update(n='RVCE Main Ground',alt=['Ground parking','Cricket ground'])
for b in data['buildings']:
 if b.get('n')=='Innovation Center':b['sty']='rvInnovation'
for t,p in ways:
 if t.get('natural')=='water' and 'Vrishabh' in t.get('name',''):
  pts=[q for q in p if -125<q[0]<25 and 120<q[1]<400]
  if pts:data['places'].append(dict(n='Vrishabhavati River',x=pts[0][0],z=pts[0][1],c='civic',a=1000))

for node in root.findall('node'):
 tags={item.get('k'):item.get('v') for item in node.findall('tag')}
 if tags.get('name')=='Aircraft Model' and tags.get('tourism')=='artwork':
  x,z=nodes[node.get('id')]
  data['places'].append(dict(n='Display Aircraft',x=x,z=z,c='civic',a=140,alt=['Aeroplane','Airplane','Aircraft Model','Plane']))


target=Path(__file__).resolve().parents[1]/'src'/'campus.mjs'
lines=target.read_text(encoding='utf8').splitlines(keepends=True)
index=next(i for i,line in enumerate(lines) if line.startswith('const data={"buildings":'))
lines[index]='const data='+json.dumps(data,separators=(',',':'))+';\n'
target.write_text(''.join(lines),encoding='utf8')
