import random




try:
    stairs=2**int(input("how many choices to give to the ball? (input N, where choices=2^N, default - 5) "))
except ValueError:
    stairs=2**5
slots=stairs+1
try:
    balls=int(input("How many balls to send? (Default - 10000) "))
except ValueError:
    balls=10000
balls_in_slots=[]

for _ in range(slots):
    balls_in_slots.append(0)



for _ in range(balls):
    ball_slot=0
    for _ in range(stairs):
        r=random.choice([-0.5,0.5])
        #print(r)
        ball_slot+=r
    ball_slot=int(ball_slot)
    balls_in_slots[int(slots/2+ball_slot)]+=1

print(balls_in_slots)


#cicle (O1 O2)    #0;1 1;2 2;3 3,4 4;5
#$O1\le x\leO2:
#$(y1-y2)/(x1-x2)x+y1-(x1*(y1-y2)/(x1-x2)),\
#
#-$,\
#$\right\}

import os
def copy(text):
    command = 'echo ' + text.strip() + '| clip'
    os.system(command)


def in_int(balls_in_slots):
    res=r"y=\left\{"
    for i in range(len(balls_in_slots)-1):
        o1=i
        o2=i+1
        res+=f"{o1}\\le x\\le{o2}:"
        y1=balls_in_slots[i]
        y2=balls_in_slots[i+1]
        x1=o1
        x2=o2
        #res+=f"(({y1}-{y2})/({x1}-{x2}))x+{y1}-({x1}\\cdot({y1}-{y2})/({x1}-{x2})),\\ "
        #res+="((y1-y2)/(x1-x2))x+y1-(x1\\cdot(y1-y2)/(x1-x2)),\\ "
        res+=f"({int((y1-y2)/(x1-x2))})x+({int(y1-(x1*(y1-y2)/(x1-x2)))}),\\ "
    res=res[:-3]
    res+=r"\right\}"
    res=res.replace("\n", "")
    res=res.replace("(0)", "0")
    res=res.replace("0x+0", "0")
    res=res.replace("0x+", "")
    copy(res)
    return res

def in_procent(balls_in_slots):
    res=r"y=\left\{"
    for i in range(len(balls_in_slots)-1):
        o1=i
        o2=i+1
        res+=f"{o1}\\le x\\le{o2}:"
        max_=max(balls_in_slots)
        try:
            y1=round((balls_in_slots[i])/max_*100,4)
        except ZeroDivisionError:
            y1=0
        try:
            y2=round((balls_in_slots[i+1])/max_*100,4)
        except ZeroDivisionError:
            y2=0
        x1=o1
        x2=o2
        res+=f"({round((y1-y2)/(x1-x2),5)})x+({round(y1-(x1*(y1-y2)/(x1-x2)),5)}),\\ "
    res=res[:-3]
    res+=r"\right\}"
    res=res.replace("(-0.0)x+0.0", "0")
    res=res.replace("(-0.0)x+", "")
    res=res.replace("(0.0)", "0")
    res=res.replace("\n", "")
    copy(res)
    return res


def hex_to_dec(n):
    alf="0123456789abcdef"
    l_res=[]
    negative=False
    if n[0]=="-":
        negative=True
    n=str(n).lower()
    if n[:2]=="0x":
        n=n[2:]
    for i in range(len(n)):
        for j in range(len(alf)):
            if n[i]==alf[j]:
                l_res.append(j)
    l_res=l_res[::-1]
    for u in range(len(l_res)):
        l_res[u]=l_res[u]*(16**u)
    if not negative:
        return sum(l_res)
    if negative:
        return -sum(l_res)


def in_colors(balls_in_slots, color, fade, in_rgb=False):
    d_color={
        "0": "#000000",
        "F": "#FFFFFF",
        "r": "#FF0000",
        "y": "#FFFF00",
        "g": "#00FF00",
        "c": "#00FFFF",
        "b": "#0000FF",
        "m": "#FF00FF"
    }
    color=d_color[color]
    fade=d_color[fade]
    l_sat=[]
    for i in range(len(balls_in_slots)):
        l_sat.append(int((balls_in_slots[i])/max(balls_in_slots)*255))
    color=color[1:]
    fade=fade[1:]
    deltas=[]
    final_result=""
    if in_rgb:
        rgbs=[]
    for i in 0,1,2:
        color_i=color[(i*2):(i*2)+2]
        fade_i=fade[(i*2):(i*2)+2]
        d=(hex_to_dec(color_i)-hex_to_dec(fade_i))
        delta=str(hex(d))
        if delta[0]=="-":
            delta="-"+delta[3:]
        else:
            delta=delta[2:]
        deltas.append(delta)
    dec_deltas=[]
    for t in deltas:
        dec_deltas.append(hex_to_dec(t))
    for p in range(len(balls_in_slots)):
        procent=round(balls_in_slots[p]/max(balls_in_slots),3)
        to_plus=[]
        for h in 0,1,2:
            to_plus.append(round(dec_deltas[h]*procent))
        output_color=""
        for c in 0,1,2:
            output_color_plus=str(hex(hex_to_dec(fade[c*2:(c+1)*2])+to_plus[c]))[2:]
            if len(output_color_plus)==1:
                output_color_plus=(output_color_plus[::-1]+"0")[::-1]
            output_color+=output_color_plus
        hex_color = '#'+output_color

        r, g, b = [int(hex_color[i:i+2], 16) for i in range(1, len(hex_color), 2)]
        if in_rgb:
            rgbs.append(hex_color)
        message = '■'
        final_result+="\x1b[38;2;{r};{g};{b}m{message}\x1b[0m".format(**vars())
    if not in_rgb:
        return final_result
    if in_rgb:
        return rgbs

while True:
    try:
        mode=int(input("enter the mode (1 - in intengers (desmos formula), 2 - in procent (desmos formula), 3 - in_colors), enter nothing for exit "))
    except ValueError:
        break
    if mode==1:
        print(in_int(balls_in_slots))
    if mode==2:
        print(in_procent(balls_in_slots))
    if mode==3:
        clr=input("Enter main color (0-black, F-white, r, y, g, c, b, m) enter \"a\" for all ")
        if clr=="a":
            colors=["0","F","r","y","g","c","b","m"]
            for i in colors:
                for j in colors:
                    print(in_colors(balls_in_slots, i, j, in_rgb=False))
        else:
            fd=input("Enter fade color (0-black, F-white, r, y, g, c, b, m) ")
            print(in_colors(balls_in_slots,clr,fd))