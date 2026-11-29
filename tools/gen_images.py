import subprocess, os
import pathlib
OUT=str(pathlib.Path(__file__).resolve().parent.parent/'src/common/art')
HEAD='''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><filter id="rr" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="2.2"/></filter>
<linearGradient id="tail" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".9"/></linearGradient></defs>'''
def dots(pts):
    return '<g fill="#fff">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" opacity="{o}"/>' for x,y,r,o in pts)+'</g>'
D=[(22,20,1.3,.6),(316,22,1.1,.5),(22,170,1.4,.6),(314,220,1.2,.6),(20,318,1.3,.5),(316,340,1.1,.5),(22,440,1.2,.5),(314,446,1.3,.6),(150,128,1,.4),(196,350,1,.4)]
def oval(y,color,x1=86,x2=250):
    return f'<path d="M{x1} {y} C{x1} {y-22} {x2} {y-24} {x2} {y-2} C{x2+2} {y+22} {x1} {y+24} {x1} {y} Z" fill="none" stroke="{color}" stroke-width="2.4"/>'
def hl(y,x1=70,x2=266,w=5):
    return f'<path d="M{x1} {y} C{x1+50} {y-6} {x2-50} {y-4} {x2} {y+4}" fill="none" stroke="#ffe066" stroke-width="{w}" stroke-linecap="round"/>'
def circ(cx,cy,plus):
    s=f'<circle cx="{cx}" cy="{cy}" r="16"/><path d="M{cx-7} {cy} l14 0"/>'
    if plus: s+=f'<path d="M{cx} {cy-7} l0 14"/>'
    return s
def svg(name,body,w=336,h=480):
    import tempfile,os
    name_svg=os.path.join(tempfile.gettempdir(),name)
    open(name_svg+'.svg','w').write(HEAD.format(w=w,h=h)+body+'</svg>')
    subprocess.run(['rsvg-convert','-w',str(w),'-h',str(h),'-o',f'{OUT}/{name}.png',name_svg+'.svg'],check=True)

# off shift background
svg('bg_off', '<rect width="336" height="480" fill="#000"/>'+dots(D)+
 '<g fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" filter="url(#rr)"><path d="M40 92 A20 20 0 1 0 64 121 A15 15 0 1 1 40 92 Z"/></g>'
 '<g stroke="#fff" stroke-width="1" opacity=".45" fill="none"><path d="M262 330 L284 318 L306 332 L312 352"/></g>'
 '<g fill="#fff"><circle cx="262" cy="330" r="2.4"/><circle cx="284" cy="318" r="2.8"/><circle cx="306" cy="332" r="2.2"/><circle cx="312" cy="352" r="2.6"/></g>'
 '<g filter="url(#rr)">'+hl(270,60,276)+oval(380,'#ffe066',80,256)+'</g>')
# on shift background
svg('bg_on','<rect width="336" height="480" fill="#000"/>'+dots(D)+'<g filter="url(#rr)">'+hl(266,56,280)+oval(390,'#fff',80,256)+'</g>')
# fix background: -/+ circles at the far left/right of each time row
def circ2(cx,cy,plus,r=18):
    s=f'<circle cx="{cx}" cy="{cy}" r="{r}"/><path d="M{cx-8} {cy} l16 0"/>'
    if plus: s+=f'<path d="M{cx} {cy-8} l0 16"/>'
    return s
svg('bg_fix','<rect width="336" height="480" fill="#000"/>'+dots(D)+
 '<g fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" filter="url(#rr)">'+circ2(32,265,0)+circ2(304,265,1)+circ2(32,333,0)+circ2(304,333,1)+
 oval(422,'#ffe066',90,246)+'</g>')
# plain background (history)
svg('bg_plain','<rect width="336" height="480" fill="#000"/>'+dots(D))
# settings background
svg('bg_settings','<rect width="336" height="480" fill="#000"/>'+dots(D)+
 '<g fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" filter="url(#rr)">'+circ2(32,210,0,24)+circ2(304,210,1,24)
 +hl(254,84,252,4)+oval(404,'#ff7a7a',50,286)+'</g>')
# first-run setup background
svg('bg_setup','<rect width="336" height="480" fill="#000"/>'+dots(D)+
 '<g fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" filter="url(#rr)">'+circ2(32,232,0,24)+circ2(304,232,1,24)
 +hl(276,84,252,4)+oval(412,'#ffe066',84,252)+'</g>')
# sparkles: opaque black tiles, 3 brightness levels (0 dim, 1 mid, 2 bright),
# one file per on-screen size because the band does not scale images
SP='<rect width="24" height="24" fill="#000"/><path d="M0 -10 C1 -3 3 -1 10 0 C3 1 1 3 0 10 C-1 3 -3 1 -10 0 C-3 -1 -1 -3 0 -10 Z" fill="{c}" transform="translate(12 12) scale({k})"/>'
for col,(r,g,b) in (('w',(255,255,255)),('y',(255,224,102))):
    for lv,(f,k) in enumerate(((.25,.8),(.6,.9),(1,1.1))):
        c='#%02x%02x%02x'%(round(r*f),round(g*f),round(b*f))
        for size in (12,14,16,18,22):
            open('/tmp/st.svg','w').write(HEAD.format(w=24,h=24)+SP.format(c=c,k=k)+'</svg>')
            subprocess.run(['rsvg-convert','-w',str(size),'-h',str(size),'-o',f'{OUT}/star_{col}{lv}_{size}.png','/tmp/st.svg'],check=True)
# meteor: opaque black tile, tail fades into black, head at bottom-left
for n,c in (('meteor_w','#ffffff'),('meteor_y','#ffe066')):
    svg(n,f'<defs><linearGradient id="t2" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#dddddd"/></linearGradient></defs><rect width="46" height="50" fill="#000"/><line x1="6" y1="44" x2="40" y2="4" stroke="url(#t2)" stroke-width="2.2" stroke-linecap="round"/><circle cx="6" cy="44" r="2.6" fill="{c}"/>',46,50)
# moon and constellation as small separate images (positioned in the page)
svg('moon','<rect width="52" height="52" fill="#000"/><g transform="translate(-16 -88)" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" filter="url(#rr)"><path d="M40 92 A20 20 0 1 0 64 121 A15 15 0 1 1 40 92 Z"/></g>',52,52)
svg('constellation','<rect width="58" height="42" fill="#000"/><g transform="translate(-258 -314)"><g stroke="#fff" stroke-width="1" opacity=".45" fill="none"><path d="M262 330 L284 318 L306 332 L312 352"/></g><g fill="#fff"><circle cx="262" cy="330" r="2.4"/><circle cx="284" cy="318" r="2.8"/><circle cx="306" cy="332" r="2.2"/><circle cx="312" cy="352" r="2.6"/></g></g>',58,42)
# hand-drawn pieces as small images (the band places small images correctly)
ROUGH='<g fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#rr)">{}</g>'
def hl_img(w, h=14):
    # yellow marker stroke, slightly curved
    d=f'M5 {h/2} C{w*0.25} {h/2-3} {w*0.7} {h/2-1} {w-5} {h/2+2}'
    svg(f'hl_{w}','<rect width="%d" height="%d" fill="#000"/>'%(w,h)+ROUGH.format(f'<path d="{d}" stroke="#ffe066" stroke-width="5"/>'),w,h)
def oval_img(name, color, w, h):
    x1,x2,y=5,w-5,h/2
    d=f'M{x1} {y} C{x1} {y-h*0.42} {x2} {y-h*0.46} {x2} {y-1} C{x2+1} {y+h*0.42} {x1} {y+h*0.46} {x1} {y} Z'
    svg(name,'<rect width="%d" height="%d" fill="#000"/>'%(w,h)+ROUGH.format(f'<path d="{d}" stroke="{color}" stroke-width="2.4"/>'),w,h)
def circ_img(name, d, plus):
    r=d/2-4; c=d/2; k=d*0.17
    body=f'<circle cx="{c}" cy="{c}" r="{r}" stroke="#fff" stroke-width="2.4"/><path d="M{c-k} {c} l{2*k} 0" stroke="#fff" stroke-width="2.6"/>'
    if plus: body+=f'<path d="M{c} {c-k} l0 {2*k}" stroke="#fff" stroke-width="2.6"/>'
    svg(name,'<rect width="%d" height="%d" fill="#000"/>'%(d,d)+ROUGH.format(body),d,d)
for w in (168,216,224): hl_img(w)
oval_img('oval_y_176x54','#ffe066',176,54)
oval_img('oval_w_176x54','#ffffff',176,54)
oval_img('oval_y_156x48','#ffe066',156,48)
oval_img('oval_y_168x52','#ffe066',168,52)
oval_img('oval_r_236x48','#ff7a7a',236,48)
for d in (48,56):
    circ_img(f'circ_m_{d}',d,False); circ_img(f'circ_p_{d}',d,True)
# app icon
svg('logo','<rect width="192" height="192" rx="44" fill="#000"/><g transform="translate(96 84) scale(4)"><path d="M0 -10 C1 -3 3 -1 10 0 C3 1 1 3 0 10 C-1 3 -3 1 -10 0 C-3 -1 -1 -3 0 -10 Z" fill="#ffe066"/></g>'
 '<g filter="url(#rr)"><path d="M46 150 C80 144 120 144 148 152" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>'
 '<circle cx="150" cy="40" r="3" fill="#fff"/><circle cx="40" cy="56" r="2" fill="#fff" opacity=".7"/>',192,192)
