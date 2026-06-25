import math

waveno=int(input("Enter the number of waves: "))
axialwaves=[]
nonaxialwaves=[]
nonaxialphaseang=[]
axialphaseang=[]
vx=0
vy=0
for i in range(waveno):
    wave=float(input("Enter the magnitude of wave:"))
    ang=int(input("Enter the phase difference betweeen reference wave:"))
    if(ang%90==0):
        axialwaves.append(wave)
        axialphaseang.append(ang)
    else:
        nonaxialwaves.append(wave)
        nonaxialphaseang.append(ang)
for j in axialphaseang:
    axis=j//90
    waveidx=axialphaseang.index(j)
    if (axis==1):
        vy=vy+axialwaves[waveidx]
    elif (axis==-1):
        vy=vy-axialwaves[waveidx]
    elif (axis==0):
        vx=vx+axialwaves[waveidx]
    elif (axis==2 or axis==-2):
        vx=vx-axialwaves[waveidx]
    elif (axis==-3):
        vy=vy+axialwaves[waveidx]
    elif (axis==3):
        vy=vy-axialwaves[waveidx]
for u in nonaxialphaseang:
    waveidx=nonaxialphaseang.index(u)
    newwave=nonaxialwaves[waveidx]
    if u>0:
        if (u>0 and u<90):
            vx=vx+newwave*(math.cos(math.radians(u)))
            vy=vy+newwave*(math.sin(math.radians(u)))
        elif (u>90 and u<180):
            vy=vy+newwave*(math.sin(math.radians(u)))
            vx=vx-newwave*(math.cos(math.radians(u)))
        elif (u>180 and u<270):
            v=u-180
            vx=vx-newwave*(math.cos(math.radians(v)))
            vy=vy-newwave*(math.sin(math.radians(v)))
        elif (u>270 and u<360):
            v=u-270
            vx=vx+newwave*(math.sin(math.radians(v)))
            vy=vy-newwave*(math.cos(math.radians(v)))
    else:
        waveidx=nonaxialphaseang.index(u)
        newwave=nonaxialwaves[waveidx]
        u=-u
        if (u>0 and u<90):
            vy=vy-newwave*(math.sin(math.radians(u)))
            vx=vx+newwave*(math.cos(math.radians(u)))
        elif (u>90 and u<180):
            v=u-90
            vy=vy-newwave*(math.cos(math.radians(v)))
            vx=vx-newwave*(math.sin(math.radians(v)))
        elif (u>180 and u<270):
            v=u-180
            vy=vy+newwave*(math.sin(math.radians(v)))
            vx=vx-newwave*(math.cos(math.radians(v)))
        elif (u>270 and u<360):
            v=u-270
            vy=vy+newwave*(math.cos(math.radians(v)))
            vx=vx+newwave*(math.sin(math.radians(v)))
print("Vx=",vx)
print("Vy=",vy)
if (vx>0 and vy>0):
    print("Resultant is in First Quadrant")
elif (vx<0 and vy>0):
    vx=-vx
    print("Resultant is in Second Quadrant")
elif (vx<0 and vy<0):
    vx=-vx
    vy=-vy
    print("Resultant is in Third Quadrant")
else:
    vy=-vy
    print("Resultant is in Fourth Quadrant")
vres=(vx**2 + vy**2)**0.5
print("Resultant is Vres=",vres)
newphasediff=math.degrees(math.atan(vy/vx))
print("Phase difference of Resultant is ",newphasediff)

