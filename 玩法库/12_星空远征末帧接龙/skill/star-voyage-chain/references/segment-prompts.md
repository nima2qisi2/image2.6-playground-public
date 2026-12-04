# 六段提示词原文（v3 定版案例）

英文原文，生成时逐字使用（第 2 段起第一句为首帧锁定句，造型锁句每段逐字重复）。第 1–4 段与 v2 相同（v3 直接复用成片），第 5–6 段为 v3 新写。声音段已并入各段末尾。

共用造型锁句（每段逐字重复）：

```text
The spacecraft is always exactly the same: a small sleek white craft, rounded smooth body, one round cockpit window, two short wings, twin blue engine glow.
```

## 第 1 段 · 城市峡谷（0–250m，后方追拍，快）

```text
10 seconds, 16:9, photorealistic cinematic footage, camera flying outside close behind a small spacecraft, fast energetic chase shot, keeping a constant close distance, no cuts. The spacecraft is always exactly the same: a small sleek white craft, rounded smooth body, one round cockpit window, two short wings, twin blue engine glow. It lifts off from a rooftop helipad in a neon-lit night megacity and dives forward between towering skyscrapers, banking left and right through the urban canyon, windows and neon signs streaking past close on both sides, streets with rivers of car headlights far below, slight speed motion blur at the frame edges. WITH SOUND, audio rendered: rushing wind, soft blue engine hum rising with speed, distant city hum below, absolutely no human voice, no speech, no music. No text, no watermark, no logo.
```

## 第 2 段 · 盘旋鸟瞰（250m–3km，盘旋上升）

```text
Use the reference image as the first frame, start with exactly the same composition and light, continuing seamlessly. 10 seconds, 16:9, photorealistic cinematic footage, camera flying outside behind the small spacecraft, no cuts. [造型锁句] It pulls up out of the street canyon and climbs in a wide spiral around the tallest illuminated supertall tower of the night city, the camera following the spiral; below, the whole city becomes a bird's-eye grid of golden streets, highways curving like veins of light, rooftops and towers shrinking as the craft gains height, ending high above the skyline with the city spread out like a glowing circuit board. WITH SOUND: rushing wind thinning as they climb, soft engine hum, city hum fading below, no human voice, no speech, no music. No text, no watermark, no logo.
```

## 第 3 段 · 穿云（3–12km，先压后放）

```text
Use the reference image as the first frame, start with exactly the same bird's-eye night city view and light, continuing seamlessly. 10 seconds, 16:9, photorealistic cinematic footage, no cuts. The camera tilts up from the glowing city below and follows the small spacecraft climbing steeply ahead: [造型锁句]. It punches up into a thick cloud layer, the frame whiting out completely in mist for a moment, then bursts out above a vast moonlit sea of clouds; far below through gaps in the clouds the golden glow of the city shines through faintly. The craft settles into level flight above the cloud sea under a starry sky. WITH SOUND: rushing wind, a muffled whoosh inside the cloud layer, then sudden quiet thin air and soft engine hum above the clouds, no human voice, no speech, no music. No text, no watermark, no logo.
```

## 第 4 段 · 平流层（12–100km，渐空）

```text
Use the reference image as the first frame, start with exactly the same composition and light, continuing seamlessly. 10 seconds, 16:9, photorealistic cinematic footage, camera flying outside behind the small spacecraft at a constant distance, the craft holding the same size in frame, no cuts. [造型锁句] It climbs steadily away from the cloud sea: the sky deepens from deep blue to violet to near black, stars sharpen, the curved horizon of Earth bends into view with a thin glowing blue line of atmosphere, the clouds far below becoming a curved white floor at the frame's bottom edge. Slow, vast, quiet. WITH SOUND: thin air fading to near silence, soft engine hum, one faint radio chirp, no human voice, no speech, no music. No text, no watermark, no logo.
```

## 第 5 段 · UFO 接触（100–400km，事件段）

```text
Use the reference image as the first frame, start with exactly the same composition and light, continuing seamlessly. 10 seconds, 16:9, photorealistic cinematic footage, camera flying outside behind the small spacecraft at a constant distance, the craft holding the same size in frame, no cuts. [造型锁句] In low Earth orbit above the glowing atmosphere line, a silent metallic disc, an unidentified flying object with a ring of soft white lights, slides into frame and paces alongside the small craft, matching its speed; a pale beam of light sweeps once across the small craft; then the disc tilts, accelerates away in a sudden streak toward a distant point of light that blooms and swells into a slowly rotating ring of light ahead. WITH SOUND: near silence, soft engine hum, a low pulsing electronic tone while the disc is near, a rising shimmer as the ring blooms, no human voice, no speech, no music. No text, no watermark, no logo.
```

## 第 6 段 · 虫洞→黑洞（物理失效，敬畏收尾）

```text
Use the reference image as the first frame, start with exactly the same composition and light, continuing seamlessly. 10 seconds, 16:9, photorealistic cinematic footage in the style of a big-budget interstellar epic, camera flying outside behind the small spacecraft, no cuts. [造型锁句] The craft dives into the glowing wormhole ring: a rushing tunnel of violet and white light streaks, then bursts out into a different star system facing a colossal black hole with a brilliant golden accretion disk, light bending around its shadow in a perfect gravitational lens; the craft skims above the glowing disk, silhouetted against its light, and slows into a majestic drift as the shot ends. WITH SOUND: a roaring rush inside the tunnel, then deep cosmic silence with a low gravitational hum and faint shimmering tones, no human voice, no speech, no music. No text, no watermark, no logo.
```

## 变体：《CITY RUN》30 秒刺激版三段（要点）

从第 1 段末帧分叉，运镜统一改"VERY fast aggressive chase shot, strong speed sensation"，造型锁不变：

1. **巴士险情**：俯冲到街道高度穿行车流，绕塔压弯，直冲横穿的双层巴士、最后一瞬拉起擦过车顶。声音加近失瞬间的 deep whoosh。
2. **穿楼火花**：贴巴士顶加速，穿两栋楼之间仅比机身略宽的缝隙，翼尖刮巨型霓虹牌擦出火花，冲出到大街上空。
3. **立交收尾**：俯冲钻入多层立交桥群，在桥面与立柱间穿行，从龙门架下贴身穿过，随后拉升到天际线之上减速滑翔收尾。

HUD 改速度表型（SPEED 峰值约 500 km/h＋ALTITUDE m＋险情窗口 PROXIMITY ALERT 红闪），脚本思路同 `make_altitude_hud.py`，参数换成速度曲线与警报窗口。
