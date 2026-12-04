#!/usr/bin/env python3
# make_altitude_hud.py —— 星空远征高度/距离 UI：逐帧渲染 1440 张透明面板图（280x450）。
#
# 为什么不用视频模型画：模型画的数字必错位/乱码。为什么必须分段计速：
# 高度曲线按六段关键点分段插值，全程匀速会和画面对不上（见 SKILL.md 刻度诚实原则）。
#
# 本脚本是定版案例（城市→虫洞→黑洞）的参考实现，改案例时改下面三张表：
#   PTS    六段高度关键点（km）：城市 0->0.25 / 鸟瞰 ->3 / 穿云 ->12 / 平流层 ->100
#          第 5 段（地月级跨度）在 alt() 里走几何增速；本案例第 5 段是近地事件段（100->400 线性）。
#   ZONES  每段区域名，必须与该段画面内容一致。
#   失效段  进虫洞后物理失效：本案例 50-53s 数字乱码+SIGNAL LOST，53s 起 DISTANCE: UNKNOWN。
#          写实路线（终点月球）则把失效段整段删掉，第 6 段改 LUNAR ORBIT ALT 即可。
#
# 用法：python3 make_altitude_hud.py [输出目录]   （默认 ./hud）
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("./hud")
os.makedirs(OUT, exist_ok=True)
W, H = 280, 450
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def fb(s): return ImageFont.truetype(FB, s)
def fr(s): return ImageFont.truetype(FR, s)

PTS = [0, 0.25, 3, 12, 100, 400]  # seg1..seg5 起止高度（km），seg6 走失效逻辑
def alt(t):
    seg = min(int(t // 10), 4)
    u = (t - seg * 10) / 10
    return PTS[seg] + (PTS[seg + 1] - PTS[seg]) * u

def zone(t, a):
    if t < 10: return "CITY CANYON"
    if t < 20: return "SKYLINE"
    if t < 30: return "ABOVE THE CLOUDS"
    if t < 40: return "KARMAN LINE" if a >= 95 else "STRATOSPHERE"
    if t < 50: return "UNIDENTIFIED CONTACT"
    if t < 53: return "WORMHOLE TRANSIT"
    return "ANOTHER STAR SYSTEM"

def status(t):
    if t < 20: return "STATUS: CALM", (120, 255, 170, 255)
    if t < 40: return "STATUS: SILENT", (170, 215, 255, 255)
    if t < 50: return "STATUS: CONTACT", (255, 190, 90, 255)
    if t < 53:
        return "STATUS: SIGNAL LOST", (255, 95, 85, 255) if int(t * 3) % 2 == 0 else (255, 160, 160, 255)
    return "STATUS: BEYOND", (205, 170, 255, 255)

BLUE = (160, 210, 255, 255)
WHITE = (245, 248, 255, 255)
DIM = (170, 190, 220, 255)
LINE = (160, 210, 255, 120)
RED = (255, 95, 85, 255)
VIOLET = (205, 170, 255, 255)
MAXLOG = math.log10(384400)
random.seed(42)

for n in range(1440):
    t = n / 24
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([2, 2, W - 3, H - 3], radius=16, fill=(8, 12, 28, 165),
                         outline=(160, 210, 255, 200), width=2)
    if t < 50:  # 正常飞行段：ALTITUDE 主读数（<1km 显示 m）
        a = alt(t)
        dr.text((W // 2, 18), "ALTITUDE", font=fb(19), fill=DIM, anchor="ma")
        if a < 1:
            dr.text((W // 2, 50), f"{a * 1000:,.0f}", font=fb(40), fill=BLUE, anchor="ma")
            dr.text((W // 2, 100), "m", font=fr(15), fill=DIM, anchor="ma")
        else:
            dr.text((W // 2, 50), f"{a:,.0f}" if a >= 1000 else f"{a:,.1f}",
                    font=fb(40), fill=BLUE, anchor="ma")
            dr.text((W // 2, 100), "km", font=fr(15), fill=DIM, anchor="ma")
        frac = math.log10(max(a, 0.1)) / MAXLOG if a > 0 else 0
        mid = ("CLIMB RATE", "CONSTANT") if t < 40 else ("OBJECT", "CLASS: UNKNOWN")
    elif t < 53:  # 虫洞穿越：数字乱码
        dr.text((W // 2, 18), "DISTANCE", font=fb(19), fill=DIM, anchor="ma")
        glitch = "".join(random.choice("0123456789") for _ in range(6))
        dr.text((W // 2, 50), glitch, font=fb(40), fill=RED, anchor="ma")
        dr.text((W // 2, 100), "km", font=fr(15), fill=DIM, anchor="ma")
        frac = 1.0
        mid = ("SPACETIME", "CURVATURE: EXTREME")
    else:  # 失效后：UNKNOWN
        dr.text((W // 2, 18), "DISTANCE", font=fb(19), fill=DIM, anchor="ma")
        dr.text((W // 2, 50), "UNKNOWN", font=fb(34), fill=VIOLET, anchor="ma")
        dr.text((W // 2, 100), "uncharted system", font=fr(15), fill=DIM, anchor="ma")
        frac = 1.0
        mid = ("OBJECT", "BLACK HOLE")
    dr.line([20, 130, W - 20, 130], fill=LINE, width=1)
    dr.text((W // 2, 146), zone(t, alt(t) if t < 50 else 0), font=fb(15), fill=WHITE, anchor="ma")
    bx0, bx1, by = 24, W - 24, 196
    dr.rounded_rectangle([bx0, by, bx1, by + 12], radius=6, outline=DIM, width=1)
    fw = int((bx1 - bx0) * max(0.0, min(1.0, frac)))
    if fw > 4:
        dr.rounded_rectangle([bx0, by, bx0 + fw, by + 12], radius=6, fill=BLUE)
    dr.text((bx0, by + 22), "EARTH", font=fr(12), fill=DIM, anchor="la")
    dr.text((bx1, by + 22), "MOON 384,400 km" if t < 50 else "ANOMALY",
            font=fr(12), fill=DIM, anchor="ra")
    dr.line([20, 258, W - 20, 258], fill=LINE, width=1)
    dr.text((W // 2, 276), mid[0], font=fr(13), fill=DIM, anchor="ma")
    dr.text((W // 2, 300), mid[1], font=fb(17), fill=WHITE, anchor="ma")
    dr.line([20, 344, W - 20, 344], fill=LINE, width=1)
    st, sc = status(t)
    dr.text((W // 2, 362), st, font=fb(17), fill=sc, anchor="ma")
    dr.text((W // 2, 398), "STAR VOYAGE", font=fr(12), fill=DIM, anchor="ma")
    img.save(f"{OUT}/hud_{n:04d}.png")
print("done 1440")
