import sys, qrcode
from PIL import Image, ImageDraw, ImageFont
import sys
U=sys.argv[2] if len(sys.argv)>2 else 'HTTPS://GO.TERRACE.ZONE/CC'; OUT=sys.argv[1]
q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=0); q.add_data(U); q.make(fit=True)
m=q.get_matrix(); n=len(m); S=40; C=(0xf0,0xe8,0xfa,255)
im=Image.new('RGBA',(n*S,n*S),(0,0,0,0)); d=ImageDraw.Draw(im)
def finder(r,c): return (r<7 and c<7) or (r<7 and c>=n-7) or (r>=n-7 and c<7)
hc=n//2; hr=2
def clear(r,c): return abs(r-hc)<=hr and abs(c-hc)<=hr
for r in range(n):
  for c in range(n):
    if m[r][c] and not finder(r,c) and not clear(r,c):
      p=S*0.09; d.ellipse([c*S+p,r*S+p,(c+1)*S-p,(r+1)*S-p],fill=C)
for (r,c) in [(0,0),(0,n-7),(n-7,0)]:
  x,y=c*S,r*S
  d.rounded_rectangle([x,y,x+7*S-1,y+7*S-1],radius=int(S*2.2),fill=C)
  d.rounded_rectangle([x+S,y+S,x+6*S-1,y+6*S-1],radius=int(S*1.5),fill=(0,0,0,0))
  d.rounded_rectangle([x+2*S,y+2*S,x+5*S-1,y+5*S-1],radius=int(S*1.0),fill=C)
# spouting whale glyph (Noto Color Emoji U+1F433 silhouette)
f=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
g=Image.new('RGBA',(160,160),(0,0,0,0)); ImageDraw.Draw(g).text((10,10),'\U0001F433',font=f,embedded_color=True)
a=g.split()[3]; a=a.crop(a.getbbox())
box=(2*hr+1)*S*0.92; sc=box/max(a.size); a=a.resize((round(a.width*sc),round(a.height*sc)),Image.LANCZOS).point(lambda v:255 if v>110 else 0)
x0=round(hc*S+S/2-a.width/2); y0=round(hc*S+S/2-a.height/2)
im.paste(C,(x0,y0,x0+a.width,y0+a.height),a)
im.save(OUT); print(n)
