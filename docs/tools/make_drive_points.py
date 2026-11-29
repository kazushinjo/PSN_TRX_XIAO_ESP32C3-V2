"""送信ドライブ段の確認（平衡変調器〜Q18）の測定点の図を作る（V2 Ver 1.4 の基板）。

部品を付けた後、上から触れるのは縦に立てた抵抗・インダクタの頭と、足の太い
Q19 の脚だけ（円板コンデンサや TO-92 の足、はんだ面は使わない）。Q19 は付け、RFC1 は付けない状態。その所だけを描く。
  A: L8・L9 の頭（キャリア）  B: L10・L11 の頭（音声）
  C: Q19 の G の脚（GND は S の脚）・L15 の頭（ドライブ段の出力）
  直流: R66 の頭（Q18 B）・R72 の頭（TX12V）
頭 = 曲げて上に出ている足 = 2 番パッドのネット（1 番パッドの上に本体が立つ）。

使い方（リポジトリのトップで）:
    python3 docs/tools/make_drive_points.py
kicad-cli（KiCad 10）と rsvg-convert が要る（3D 表示の作成に 1 分ほどかかる）。
出力は manual/images/drive-test-points-top.png。
"""
import base64, os, subprocess, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KCLI = os.environ.get('KICAD_CLI', '/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli')
S = tempfile.mkdtemp()
R = os.environ.get('RENDER_TOP')
if not R:
    R = f'{S}/top.png'
    subprocess.run([KCLI, 'pcb', 'render', '--side', 'top', '-w', '2400', '-h', '2400', '--quality', 'high',
                    '-o', R, os.path.join(ROOT, 'kicad', 'PSN_TRX.kicad_pcb')], check=True, capture_output=True)
# 2400×2400（実際は 2384×2384）で描いたときの基板の縁: 画素 x 34〜2349・y 72〜2311
# 基板の外形 x 81.45〜215.55mm・y 25.135〜154.865mm
PX = 17.265; X0 = 81.45 - 34 / PX; Y0 = 25.135 - 72 / PX; IW = 2384 / PX
img = base64.b64encode(open(R, 'rb').read()).decode()
AC = '#ea580c'; DC = '#2563eb'
FONT = 'font-family="Hiragino Sans, Hiragino Kaku Gothic ProN, sans-serif"'

# (色, x, y, ラベル, ラベル x, ラベル y)  座標は基板の mm
pts = [
    (AC, 160.60, 99.60, 'A  L8 の頭', 156.0, 113.5),
    (AC, 153.30, 90.30, 'A  L9 の頭', 155.0, 84.5),
    (AC, 141.52, 94.16, 'B  L10 の頭', 145.5, 97.5),
    (AC, 141.21, 107.17, 'B  L11 の頭', 128.0, 115.5),
    (AC, 112.03, 130.35, 'C  Q19 の G の脚', 101.5, 141.0),
    (AC, 129.09, 129.63, 'C  L15 の頭', 134.0, 124.0),
    (DC, 106.60, 98.90, 'Q18 B  R66 の頭', 101.0, 106.0),
    (DC, 122.50, 144.97, 'TX12V  R72 の頭', 126.0, 141.0),
]
gnd = [(114.58, 130.35), (146.90, 107.20), (150.40, 77.60), (113.90, 92.57), (106.30, 92.57),
       (120.25, 92.57), (146.90, 120.50)]

def W(t, fs):
    return sum(fs * (0.66 if ord(c) < 128 else 1.0) for c in t)

fs = 1.6
o, top = [], []
for c, x, y, t, lx, ly in pts:
    w = W(t, fs)
    ex = min(max(x, lx - 0.4), lx + w + 0.4); ey = ly - fs * 0.33
    o.append(f'<line x1="{x}" y1="{y}" x2="{ex}" y2="{ey}" stroke="#fff" stroke-width="0.55"/>')
    o.append(f'<line x1="{x}" y1="{y}" x2="{ex}" y2="{ey}" stroke="{c}" stroke-width="0.3"/>')
    top.append(f'<circle cx="{x}" cy="{y}" r="1.15" fill="none" stroke="#fff" stroke-width="0.7"/>')
    top.append(f'<circle cx="{x}" cy="{y}" r="1.15" fill="none" stroke="{c}" stroke-width="0.45"/>')
    top.append(f'<rect x="{lx-0.4}" y="{ly-fs*0.98}" width="{w+0.8}" height="{fs*1.3}" rx="0.3" fill="#fff" stroke="{c}" stroke-width="0.25"/>')
    top.append(f'<text x="{lx}" y="{ly}" font-size="{fs}" fill="{c}" font-weight="bold">{t}</text>')
for x, y in gnd:
    top.append(f'<rect x="{x-1.0}" y="{y-1.0}" width="2.0" height="2.0" fill="none" stroke="#fff" stroke-width="0.5"/>')
    top.append(f'<rect x="{x-1.0}" y="{y-1.0}" width="2.0" height="2.0" fill="none" stroke="#111" stroke-width="0.2"/>')
top.append('<text x="113.0" y="134.4" font-size="1.4" fill="#fff" stroke="#000" stroke-width="0.35" paint-order="stroke" font-weight="bold">S（GND）</text>')

vx, vy, vw, vh = 100, 72, 70, 78
K = 14
main = f'''<svg x="0" y="14" width="{vw*K}" height="{vh*K}" viewBox="{vx} {vy} {vw} {vh}">
<image x="{X0}" y="{Y0}" width="{IW}" height="{IW}" href="data:image/png;base64,{img}"/>
{''.join(o + top)}</svg>'''
LX = vw * K + 24; y = 40; lg = []
legend = [
    ('h', 'オシロで測る所（送信中）', ''),
    ('A', 'L8・L9 の頭', 'キャリア 約 4Vpp（L8 が I、L9 が Q）'),
    ('B', 'L10・L11 の頭', '音声 0.1〜0.4Vpp（L10 が I、L11 が Q）'),
    ('C', 'Q19 の G の脚（L15 の頭も同じ所）', 'ドライブ段の出力。out 10 で約 0.3〜0.6Vpp、AC 結合'),
    ('h', 'テスターで測る所（直流）', ''),
    ('dc', 'Q18 B（R66 の頭）… 約 2.1V', ''),
    ('dc', 'TX12V（R72 の頭）… 11〜13.8V', ''),
    ('h', '', ''),
    ('g', 'GND（Q19 の S の脚、R60・R63〜R68 の頭）', ''),
    ('t', 'C は Q19 の G の脚にプローブの先を当て、GND スプリングを', ''),
    ('t', 'すぐ横の S の脚へ（2.55mm）。これが一番正確。', ''),
    ('t', 'A は GND を短い線（5cm 以下）で R63・R64 の頭へ。', ''),
    ('t', 'B は 1kHz なので GND 線は長くてもよい。', ''),
    ('t', 'A を測ると L8・L9 の同調が少しずれる（プローブ約 15pF）。', ''),
    ('t', '', ''),
    ('t', 'Q19 は付け、RFC1 は付けない（Q19 は増幅しない）。', ''),
    ('t', '部品を付けた基板を表から見た図（KiCad の 3D 表示、V2 Ver 1.4）。', ''),
]
for kind, a, b in legend:
    if kind == 'h':
        y += 14; lg.append(f'<text x="{LX}" y="{y}" font-size="19" font-weight="bold">{a}</text>'); y += 26
    elif kind in 'ABC':
        y += 10
        lg.append(f'<circle cx="{LX+12}" cy="{y-6}" r="11" fill="{AC}"/><text x="{LX+12}" y="{y-1}" font-size="14" fill="#fff" font-weight="bold" text-anchor="middle">{kind}</text>')
        lg.append(f'<text x="{LX+32}" y="{y-4}" font-size="15" font-weight="bold" fill="#111">{a}</text>')
        lg.append(f'<text x="{LX+32}" y="{y+15}" font-size="13.5" fill="#444">{b}</text>'); y += 38
    elif kind == 'dc':
        lg.append(f'<rect x="{LX+4}" y="{y-13}" width="16" height="16" rx="3" fill="{DC}"/><text x="{LX+30}" y="{y}" font-size="15" fill="{DC}" font-weight="bold">{a}</text>'); y += 28
    elif kind == 'g':
        y += 6
        lg.append(f'<rect x="{LX+5}" y="{y-12}" width="14" height="14" fill="none" stroke="#111" stroke-width="2.5"/><text x="{LX+30}" y="{y}" font-size="15" font-weight="bold">{a}</text>'); y += 8
    else:
        y += 23; lg.append(f'<text x="{LX}" y="{y}" font-size="13.5" fill="#333">{a}</text>')
Wd = LX + 450; H = max(vh * K + 14, y + 20)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{H+30}" viewBox="0 -30 {Wd} {H+30}" {FONT}>
<rect x="0" y="-30" width="{Wd}" height="{H+30}" fill="#fff"/>
<text x="10" y="2" font-size="22" font-weight="bold">送信ドライブ段の測定点（部品を付けた基板を表から）</text>
{main}{''.join(lg)}</svg>'''
open(f'{S}/f.svg', 'w').write(svg)
dst = os.path.join(ROOT, 'manual', 'images', 'drive-test-points-top.png')
subprocess.run(['rsvg-convert', '-z', '1.5', f'{S}/f.svg', '-o', dst], check=True)
print(os.path.relpath(dst, ROOT))
