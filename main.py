import os,struct,zlib
W=H=1024
PAPER=(246,241,231); INK=(22,30,48); NAVY=(16,34,64)
RED=(176,32,32); TEAL=(14,110,110); GOLD=(176,124,20)
GREY=(88,94,106); WHITE=(253,251,245); ORANGE=(214,96,20)
P=bytearray(bytes(PAPER) * (W * H))
def px(x,y,c):
    if 0 <= x < W and 0 <= y < H:
        i=(y * W + x) * 3
        P[i:i + 3]=bytes(c)
def rect(x,y,w,h,c):
    b=bytes(c)
    x0,x1=max(x,0),min(x + w,W)
    if x1 <= x0:
        return
    row=b * (x1 - x0)
    for yy in range(max(y,0),min(y + h,H)):
        i=(yy * W + x0) * 3
        P[i:i + len(row)]=row
def circ(cx,cy,r,c):
    for yy in range(cy - r,cy + r + 1):
        for xx in range(cx - r,cx + r + 1):
            if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                px(xx,yy,c)
def line(x0,y0,x1,y1,c):
    n=max(abs(x1 - x0),abs(y1 - y0),1)
    for i in range(n + 1):
        px(x0 + (x1 - x0) * i // n,y0 + (y1 - y0) * i // n,c)
def poly(pts,c):
    ys=[p[1] for p in pts]
    for y in range(min(ys),max(ys) + 1):
        xs=[]
        for i in range(len(pts)):
            x0,y0=pts[i]; x1,y1=pts[(i + 1) % len(pts)]
            if y0 <= y < y1 or y1 <= y < y0:
                xs.append(x0 + (y - y0) * (x1 - x0) // (y1 - y0))
        xs.sort()
        for k in range(0,len(xs) - 1,2):
            for x in range(xs[k],xs[k + 1] + 1):
                px(x,y,c)
CS="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ., :-"
G=["01110100011000111111100011000110001",
"11110100011000111110100011000111110",
"01110100011000010000100001000101110",
"11110100011000110001100011000111110",
"11111100001000011110100001000011111",
"11111100001000011110100001000010000",
"01110100011000010111100011000101111",
"10001100011000111111100011000110001",
"01110001000010000100001000010001110",
"00111000100001000010000101001001100",
"10001100101010011000101001001010001",
"10000100001000010000100001000011111",
"10001110111010110101100011000110001",
"10001110011010110011100011000110001",
"01110100011000110001100011000101110",
"11110100011000111110100001000010000",
"01110100011000110001101011001001101",
"11110100011000111110101001001010001",
"01111100001000001110000010000111110",
"11111001000010000100001000010000100",
"10001100011000110001100011000101110",
"10001100011000110001100010101000100",
"10001100011000110101101011010101010",
"10001100010101000100010101000110001",
"10001100010101000100001000010000100",
"11111000010001000100010001000011111",
"01110100011001110101110011000101110",
"00100011000010000100001000010001110",
"01110100010000100110010001000011111",
"11111000100010000010000011000101110",
"00010001100101010010111110001000010",
"11111100001111000001000011000101110",
"00110010001000011110100011000101110",
"11111000010001000100010001000010000",
"01110100011000101110100011000101110",
"01110100011000101111000010001001100",
"00000000000000000000000000000000000",
"00000000000000000000000000110001100",
"00000000000000000000011000010001000",
"00000011000110000000011000110000000",
"00000000000000001110000000000000000",
"00000000000000001110000000000000000"]
def txt(s,x,y,sc,c):
    for ch in s:
        if ch in CS:
            g=G[CS.index(ch)]
            for r in range(7):
                for cc in range(5):
                    if g[r * 5 + cc] == "1":
                        R(x + cc * sc,y + r * sc,sc,sc,c)
        x += 6 * sc
def centre(s,y,sc,c):
    T(s,(W - len(s) * 6 * sc) // 2,y,sc,c)
R,T,L,Y,C=rect,txt,line,poly,circ
def chunk(t,d):
    return struct.pack(">I",len(d)) + t + d + struct.pack(">I",zlib.crc32(t + d) & 0xffffffff)
def save(path):
    raw=b"".join(b"\x00" + bytes(P[y * W * 3:(y + 1) * W * 3]) for y in range(H))
    ihdr=struct.pack(">IIBBBBB",W,H,8,2,0,0,0)
    data=b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR",ihdr) + chunk(b"IDAT",zlib.compress(raw,9)) + chunk(b"IEND",b"")
    open(path,"wb").write(data)
def i_vote(x,y,u):
    R(x,y + 12 * u,24 * u,16 * u,NAVY)
    R(x + 3 * u,y + 9 * u,18 * u,3 * u,WHITE)
    L(x + 6 * u,y + 2 * u,x + 11 * u,y + 7 * u,RED)
    L(x + 11 * u,y + 7 * u,x + 20 * u,y - 3 * u,RED)
    R(x + 8 * u,y + 12 * u,8 * u,2 * u,WHITE)
def i_island(x,y,u):
    Y([(x,y + 16 * u),(x + 6 * u,y + 8 * u),(x + 14 * u,y + 6 * u),(x + 22 * u,y + 10 * u),(x + 24 * u,y + 18 * u),(x + 16 * u,y + 24 * u),(x + 6 * u,y + 22 * u)],TEAL)
    L(x + 12 * u,y + 6 * u,x + 12 * u,y - 4 * u,INK)
    Y([(x + 12 * u,y - 4 * u),(x + 20 * u,y - 1 * u),(x + 12 * u,y + 2 * u)],RED)
def i_tanker(x,y,u):
    Y([(x,y + 16 * u),(x + 26 * u,y + 16 * u),(x + 22 * u,y + 26 * u),(x + 4 * u,y + 26 * u)],INK)
    R(x + 3 * u,y + 8 * u,6 * u,8 * u,RED)
    R(x + 11 * u,y + 8 * u,6 * u,8 * u,GOLD)
    R(x + 19 * u,y + 8 * u,4 * u,8 * u,TEAL)
    Y([(x + 6 * u,y + 8 * u),(x + 9 * u,y - 2 * u),(x + 12 * u,y + 8 * u)],ORANGE)
    Y([(x + 14 * u,y + 8 * u),(x + 17 * u,y - 4 * u),(x + 20 * u,y + 8 * u)],RED)
def i_cross(x,y,u):
    C(x + 13 * u,y + 13 * u,13 * u,WHITE)
    C(x + 13 * u,y + 13 * u,12 * u,RED)
    R(x + 11 * u,y + 4 * u,4 * u,18 * u,WHITE)
    R(x + 4 * u,y + 11 * u,18 * u,4 * u,WHITE)
def i_drone(x,y,u):
    R(x + 9 * u,y + 10 * u,8 * u,6 * u,INK)
    L(x + 2 * u,y + 4 * u,x + 9 * u,y + 10 * u,INK)
    L(x + 24 * u,y + 4 * u,x + 17 * u,y + 10 * u,INK)
    L(x + 2 * u,y + 22 * u,x + 9 * u,y + 16 * u,INK)
    L(x + 24 * u,y + 22 * u,x + 17 * u,y + 16 * u,INK)
    for cx,cy in [(2,4),(24,4),(2,22),(24,22)]:
        C(x + cx * u,y + cy * u,3 * u,GREY)
def i_school(x,y,u):
    Y([(x,y + 10 * u),(x + 13 * u,y + 2 * u),(x + 26 * u,y + 10 * u)],RED)
    R(x + 2 * u,y + 10 * u,22 * u,16 * u,GOLD)
    R(x + 10 * u,y + 18 * u,6 * u,8 * u,INK)
    L(x + 13 * u,y + 2 * u,x + 13 * u,y - 6 * u,INK)
    Y([(x + 13 * u,y - 6 * u),(x + 20 * u,y - 3 * u),(x + 13 * u,y)],TEAL)
def i_quake(x,y,u):
    pts=[(0,14),(5,14),(8,4),(11,24),(14,8),(17,20),(20,12),(26,12)]
    for a,b in zip(pts,pts[1:]):
        L(x + a[0] * u,y + a[1] * u,x + b[0] * u,y + b[1] * u,RED)
S=[
("SPAIN",["SPAIN VOTES IN SNAP","ELECTION"],["38.7M VOTERS, 350 SEATS","PP LEADS IN THE POLLS","POLLS OPEN 09:00-20:00 CET"],RED,i_vote),
("TAIWAN",["KMT WINS LOCAL POLLS","NUCLEAR VOTE PASSES"],["KMT TAKES 11 OF 22","MAYOR AND COUNTY POSTS","NUCLEAR YES 62 TO 38"],TEAL,i_island),
("HORMUZ",["TANKERS HIT BY MINES","IN STRAIT"],["TWO TANKERS EXPLODE","BURN NEAR KHASAB PORT.","IRAN SAYS DRONE DOWNED"],ORANGE,i_tanker),
("GAZA",["STRIKE KILLS TWO MSF","AID WORKERS"],["FUNERALS IN GAZA CITY","FOR TWO CLINIC GUARDS","MSF TOLL NOW 17 DEAD"],RED,i_cross),
("UKRAINE",["DRONE STRIKES KILL 10","CIVILIANS"],["SEVEN DEAD IN NIZHYN.","KYIV SANK CORVETTE","MERKURY WITH SEA DRONE"],NAVY,i_drone),
("AFGHANISTAN",["SCHOOL BLAST KILLS 10","WOUNDS 110"],["DEPOT BLAST IN ASADABAD","KUNAR. MOST WOUNDED ARE","CHILDREN"],GOLD,i_school),
("LOS ANGELES",["5.0 QUAKE SHAKES LA","NO MAJOR DAMAGE"],["TREMOR OFF MANHATTAN BEACH","FELT ACROSS LA","MAGNITUDE 5.0, USGS"],TEAL,i_quake),
]
def tile(x,y,w,h,n,lead):
    k,hl,bl,ac,ic=S[n]
    R(x,y,w,h,INK)
    R(x + 2,y + 2,w - 4,h - 4,WHITE)
    R(x + 2,y + 2,w - 4,8,ac)
    T(k,x + 16,y + 20,2,ac)
    sc=3 if lead else 2
    yy=y + 48
    for ln in hl:
        T(ln,x + 16,yy,sc,INK)
        yy += 7 * sc + 6
    yy += 6
    for ln in bl:
        T(ln,x + 16,yy,2,GREY)
        yy += 20
    if lead:
        ic(x + w - 190,y + 120,5)
    else:
        ic(x + w - 96,y + h - 100,3)
def main():
    R(14,14,996,104,NAVY)
    R(14,118,996,4,GOLD)
    centre("THE WORLD IN ONE PAGE",34,4,WHITE)
    centre("SUNDAY 29 NOVEMBER 2026",78,2,GOLD)
    tile(14,130,620,292,0,True)
    tile(646,130,364,292,1,False)
    tile(14,434,324,272,2,False)
    tile(350,434,324,272,3,False)
    tile(686,434,324,272,4,False)
    tile(14,718,492,272,5,False)
    tile(518,718,492,272,6,False)
    centre("ALSO: COP31 REJECTED - DAVIS CUP: SPAIN IN FINAL - CLOUD ONE BREACH",1000,2,GREY)
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    save(os.path.join(out,"entry.png"))
main()
