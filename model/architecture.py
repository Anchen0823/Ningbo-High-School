"""Architecture reconstructed from campus outlines and public photographs."""
from geom import *
import json
from pathlib import Path
from random import Random

data=json.loads(Path(__file__).with_name('footprints.json').read_text(encoding='utf8'))
byid={row['id']:row for row in data}
rand=Random(1898)
ivory='#fff3d8'
white='#fffdf1'
wall='#f3e5c8'
shadow='#8b929b'
blue='#258cbd'
teal='#1d688a'
stone='#cbcbc5'
roof='#a8afb2'
glass=['#45687d','#325471','#43677c','#6892a1','#506b7a','#354e63']
metal='#537085'
ink='#283842'

def row(n,w):
    return [(i-(n-1)*.5)*w/n for i in range(n)]

def pane(x,y,z,w,h,tint=None,bars=1):
    # The local normal of the glazed face is -Y.
    with material('Glass'):
        box(x,y,z,w,.09,h,tint or rand.choice(glass))
    if bars:
        for i in range(1,bars+1):
            box(x-w/2+w*i/(bars+1),y-.061,z,.087,.075,h,white)
        box(x,y-.06,z+h*.22,w,.08,.077,white)

def wing(w,d,floors=5,n=10,style='class',floor=3.8):
    h=floors*floor
    dorm=style=='dorm'
    box(0,0,h/2,w,d,h,ivory if not dorm else '#f4efe0')
    box(0,0,.38,w+.26,d+.26,.74,'#8d948f')
    for t in [0,pi]:
        with frame(0,0,t):
            y=-d/2
            for f in range(floors):
                z=(f+.55)*floor
                box(0,y-.099,z-1.33,w,.22,.42,shadow)
                box(0,y-.23,z-1.06,w+.24,.5,.15,white)
                box(0,y-.08,z+1.17,w,.19,.17,'#aea795')
                for i,x in enumerate(row(n,w-1.55)):
                    ww=(w-1.55)/n
                    pane(x,y-.04,z,ww*(.68 if dorm else .83),2.08,
                         bars=1 if dorm else 2)
                    if not dorm and (i+f)%3==0:
                        box(x+.35,y-.3,z-1.52,.98,.57,.56,'#d2d0be')
                        box(x+.35,y-.6,z-1.52,.81,.04,.4,'#747e80')
                if dorm and t==0:
                    box(0,y-.53,z-.97,w,1.12,.2,white)
                    box(0,y-1,z-.54,w,.13,.71,'#cddadc')
                    box(0,y-1,z-.14,w,.18,.1,metal)
            for side in [-1,1]:
                x=side*(w/2-.36)
                box(x,y-.18,h/2,.73,.42,h+.1,ivory)
            if dorm:
                for x in row(n-1,w-w/n):
                    box(x,y-.45,h/2,.2,1.12,h,ivory)
            # Filtered daylight at the stair landings.
            with frame(-w/2,0,-pi/2):
                for i in range(floors):
                    for x in [-d*.26,d*.26]:
                        pane(x,-.06,(i+.53)*floor,1.37,1.72)
                    box(0,-.12,(i+1)*floor-.1,d,.25,.24,stone)
    box(0,0,h+.08,w+.8,d+.86,.32,white)
    box(0,0,h+.26,w-.36,d-.32,.11,roof)
    for side in [-1,1]:
        box(0,side*(d/2-.04),h+.53,w,.22,.66,white)
        box(side*w/2,0,h+.53,.22,d,.66,white)
    if style=='class':
        # Sloping blue canopies above the teaching blocks.
        for i,x in enumerate(row(11,w-3)):
            for sign in [-1,1]:
                box(x,sign*(d/2+.15),h+.7,.22,.29,3.9,blue)
            beam((x,-d/2-.8,h+2.63),(x,d/2+.8,h+2.63),.19,teal)
        for k in [-1,1]:
            box(0,k*(d/2+.26),h+2.65,w+.56,1.58,.25,blue)
            box(0,k*(d/2+.26),h+2.81,w+.56,1.58,.085,'#73c5df')
        box(0,0,h+.83,w-4,4.7,1.12,'#75848c')
        for i in range(5):
            box(0,(i-2)*1.03,h+1.42,w-3.85,.16,.105,white)
        box(-w*.43,0,h+1.51,4.66,d-.5,2.68,wall)
        box(-w*.43,0,h+2.91,5,d-.3,.22,white)
    if dorm:
        box(-w*.39,0,h+1.52,4.53,6.85,2.55,wall)
        box(-w*.39,0,h+2.87,5,7.31,.22,white)
        for x in row(int(w/3.4),w-5):
            for dy in [-4,3.7]:
                box(x,dy,h+.74,2.4,1.98,.75,'#737b79')
                face([(x-1.15,dy-1,h+1.18),(x+1.15,dy-1,h+1.18),
                      (x+1.15,dy+1,h+1.77),(x-1.15,dy+1,h+1.77)],'#3b627c')
                box(x,dy+1,h+1.19,2.38,.48,1.28,'#c3cbd0')
                box(x,dy+1,h+1.85,2.45,.64,.1,white)
    return h

def passage(length,depth,floors=5,level=3.8):
    for x in row(round(length/5),length):
        for s in [-1,1]:
            box(x,s*(depth/2-.24),level*floors*.5,.45,.49,level*floors,ivory)
    for f in range(1,floors+1):
        z=level*f
        box(0,0,z,length,depth,.34,white)
        for s in [-1,1]:
            box(0,s*(depth/2-.12),z+.49,length,.18,.92,stone if f==floors else wall)
            box(0,s*(depth/2-.12),z+1,length,.24,.11,metal)

def bridge():
    for s in [-1,1]:
        box(s*11.4,0,11.1,4.1,9.6,22.2,ivory)
        box(s*11.4,0,22.26,4.31,9.87,.23,white)
        box(s*11.4,0,22.46,3.88,9.21,.18,roof)
        box(s*11.4,0,4.85,4.4,9.86,.27,stone)
    box(0,0,15.18,19.15,8.78,9.2,white)
    for angle in [0,pi]:
        with frame(0,0,angle):
            pane(0,-4.5,15.28,18.92,8.66,'#233f5a',0)
            for x in row(15,18.91):
                box(x,-4.59,15.28,.072,.14,8.66,stone)
            for z in range(5):
                box(0,-4.59,10.97+z*2.16,19,.14,.097,stone)
            box(0,-4.65,19.12,2.18,.54,3.26,'#8698a8')
    box(0,0,20,19.06,9.78,.58,stone)
    box(0,0,20.37,19.06,10,.17,blue)
    passage(19,8,2)
    for y in [14.5,18.7]:
        box(0,y,7.39,14.8,.55,5.55,metal)
    box(0,17,9.92,17.42,4.74,9.24,'#bbc2c7')
    box(0,19.48,9.93,14.46,.26,7.84,'#192935')
    box(0,19.61,9.93,13.92,.14,7.37,'#273848')
    box(0,16.97,14.61,17.63,4.98,.23,white)
    for s in [-1,1]:
        with frame(s*25.5,16,-s*.135):
            box(0,0,4.1,31.18,4.4,.46,stone)
            for a in [-1,1]:
                box(0,a*2.1,4.66,31.3,.39,.82,'#a5a59f')
                box(0,a*2.1,5.15,31.43,.48,.19,white)
            for x in row(5,31):
                box(x,0,2.04,.74,1.36,4.12,stone)
                box(x,0,.29,1.26,1.86,.58,shadow)
    box(0,15.6,4.15,21.8,10.7,.66,white)
    box(0,21.32,4.29,18.2,.87,1.39,'#ac3c3b')
    for i in range(5):
        cyl(0,19.3,4.5+i*.14,8.3-i*.45,.15,stone,42)

def classrooms():
    for number,ident in enumerate([1365331211,1365331210,1365331209],1):
        name=byid[ident]
        group('教学区 · '+name['name'])
        a,b,c,d=name['box']
        with frame((a+c)/2,(b+d)/2):
            wing(c-a,d-b,5,10)
    group('教学区 · 行政楼与内院')
    with frame(-237.9,106):
        wing(57.1,11.7,5,12)
    with frame(-262.55,89.52,pi*.5):
        wing(21.51,10.6,5,5,'office')
    with frame(-249.57,82.5):
        wing(17.91,8.2,5,4,'office')
    with frame(-231.71,94.2):
        wing(24.33,12.15,4,5,'office')
    with frame(-196,104.65):
        bridge()
    group('教学区 · 科技楼与天文穹顶')
    with frame(-237.5,33.55):
        wing(57.4,17.62,5,11)
    with frame(-262.3,52,pi/2):
        wing(19.5,11.8,5,4,'office')
    with frame(-272.3,40.48):
        cyl(0,0,7.7,9.59,15.4,ivory,36)
        for i in range(4):
            cyl(0,0,2.25+i*3.8,9.65,2,teal,36)
            cyl(0,0,1.2+i*3.8,9.91,.31,white,36)
        for x,y in ring(0,0,9.64,24):
            box(x,y,7.79,.24,.28,15.58,white)
        cyl(0,0,15.66,10,.58,white,36)
        cyl(0,0,16,9.3,.19,roof,36)
    with frame(-254.8,31):
        cyl(0,0,21.76,5.11,4.7,ivory,32)
        cyl(0,0,24.05,5.31,.39,blue,32)
        for j in range(8):
            r0,r1=[5*cos(i*pi/16) for i in [j,j+1]]
            for i in range(28):
                a,b=[k*tau/28 for k in (i,i+1)]
                face([(r*cos(t),r*sin(t),24.21+4.57*sin(k*pi/16)) for r,k,t in
                     [(r0,j,a),(r0,j,b),(r1,j+1,b),(r1,j+1,a)]],
                     '#7a95a8' if i%14==5 else '#c3d6dc')
    group('教学区 · 东西连廊')
    for x,start,end in [(-134,35.86,100.1),(-207,41,100.21),(-183,30,100.1)]:
        with frame(x,(start+end)/2,pi/2):
            passage(end-start,3.9)
    for y in [49.6,87.14]:
        with frame(-133.5,y,-.39):
            passage(17.8,3.53)
            box(6.5,0,9.55,5,6.5,19.15,ivory)
    for y in [30.4,68.4]:
        with frame(-195.3,y):
            passage(27.78,3.87,2)
    group('教学区 · 露天阶梯')
    with frame(-196,20):
        for i in range(9):
            r=10+i*1.3
            pts=[(r*cos(pi+j*pi/48),r*sin(pi+j*pi/48)) for j in range(49)]
            pts+=[((r-1.35)*cos(pi+j*pi/48),(r-1.35)*sin(pi+j*pi/48)) for j in range(48,-1,-1)]
            prism(pts,0,.32+i*.39,stone,'#b6947e')
            line(pts[:49],.34+i*.39,.18,white)
        cyl(0,0,.1,8.83,.2,'#e9dbc2',48)
        for i in range(7):
            a=pi+i*pi/6
            beam((9*cos(a),9*sin(a),.36),(20.4*cos(a),20.4*sin(a),3.55),.29,white)
    # Stone tablet reads right to left when seen from inside the courtyard.
    box(-196,61,.39,11,3.1,.78,'#9c9e92')
    box(-196,61,1.93,9.4,1.5,2.38,'#a59680')
    box(-196,61,3.2,9.84,1.95,.32,'#8f8a7c')
    letter('堂學中府波寧',-196,61.84,1.95,1.44,'#ffce61',pi)

def arts():
    group('文体区 · 报告厅')
    with frame(-110.35,141.3,-.48):
        def oval(r,z,h,color):
            prism(ring(0,0,r,64,r*.864),z,z+h,color)
        oval(21.45,0,.63,stone)
        oval(20.44,.56,10.28,ivory)
        with material('Glass'):
            oval(20.62,1.23,3.44,'#3d667d')
            oval(20.63,6.17,3.31,'#57748c')
        for i in range(44):
            a=i*tau/44
            box(20.63*cos(a),17.85*sin(a),5.79,.48,.46,10.74,white,a)
        for z,r in [(4.56,21.4),(9.51,21.11),(10.48,21.8)]:
            oval(r,z,.56,white)
        oval(21.64,11,.74,teal)
        oval(21.67,11.72,.27,white)
        for i in range(8):
            oval(20.83*(1-i*.123),11.97+i*.16,.21,'#64aaca' if i%2 else '#6cb2d2')
        for x in range(-18,19,2):
            l=sqrt(1-(x/20.85)**2)*17.92
            for s in [-1,1]:
                beam((x,0,13.33-abs(x)*.068),(x,l*s,12.19),.079,'#a1d3e1')
        for n in range(4):
            box(0,-19-n*.5,.47-n*.111,14+n*1.1,3.3,.24,stone)
        box(0,-18.5,4.53,16.2,6.21,.48,white)
    group('文体区 · 音乐楼')
    with frame(-79.47,140.13,pi/2):
        h=wing(45.3,14.1,3,11,'arts',4.1)
        for y in [-6,6]:
            box(0,y,h+.7,46,1.84,.31,blue)
        for i in range(7):
            x=-19+i*6
            beam((x,-5,h+.36),(x+3,5,h+2),.28,white)
        box(0,0,h+1,33,5.4,1,metal)

def residential():
    for i in range(6):
        rec=byid[1330141821+i]
        a,b,c,d=rec['box']
        if i==5: b=-31
        group('生活区 · '+('教职工宿舍' if i==5 else '宿舍区 '+str(i+1)))
        with frame((a+c)/2,(b+d)/2):
            wing(c-a,d-b,6,round((c-a)/3.68),'dorm',3.26)
            box(0,-(d-b)*.5-2.1,3.2,6.06,3.18,.31,white)
            for s in [-1,1]:
                box(s*2.78,-(d-b)*.5-3,1.6,.28,.28,3.2,stone)
        if i==5:
            box(-73,-34,9.6,7.3,6.8,19.2,wall)
    group('生活区 · 食堂')
    with frame(-32.23,-27.94):
        wing(44.1,31.8,3,10,'food',4.6)
        for y in [-11.23,11.2]:
            box(23.8,y,6.57,10.44,10.47,13.16,wall)
            box(23.8,y,13.33,11,11,.36,white)
            for i in range(3):
                box(29.1,y,2.66+i*4.37,.22,8,2.98,teal)
        for i in range(6):
            box(6,8.6-i*3.2,14.57,22.1,2.34,.69,'#7b929b')
            box(6,8.6-i*3.2,14.97,22.4,.19,.17,white)
        for x in [-15,-9]:
            for y in [-10,0,10]:
                box(x,y,15.23,4.1,3.7,1.94,stone)
                cyl(x,y,16.2,1.21,.14,metal,16)
        box(0,17.6,4.21,27,6,.52,blue)
        for x in row(6,27):
            cyl(x,19,2.1,.25,4.2,white,12)
        for i in range(3):
            box(0,19+i*.5,.32-i*.1,27+i*.5,3,.21,stone)

def build():
    classrooms()
    arts()
    residential()

