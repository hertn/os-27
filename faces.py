"""Draws the profile pictures of OS 27: uv run --no-project --with resvg-py python tools/os27-faces.py <folder>"""
import sys, resvg_py
K, W = '#2a2430', '#ffffff'
def el(x, y, a, b, c, t='', f='url(#soft)'): return f'<g filter="{f}"><ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {t}/></g>' if f else f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {t}/>'
def pa(d, c, f='url(#soft)'): return f'<g filter="{f}"><path d="{d}" fill="{c}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/></g>'
def two(x, *a, turn=0, **k): return ''.join(el(50 + s * x, *a, t=f'transform="rotate({s * turn} {50 + s * x} {a[0]})"', **k) for s in (-1, 1))
def eyes(y=53, d=11, r=4.6, c=K): return ''.join(el(50 + s * d, y, r, r * 1.12, c, f='') + el(50 + s * d + 1.5, y - 1.8, r * .32, r * .32, W, f='') for s in (-1, 1))
def smile(y, w=5): return f'<path d="M{50-w} {y}q{w/2} {w*.8} {w} 0q{w/2} {w*.8} {w} 0" fill="none" stroke="{K}" stroke-width="2" stroke-linecap="round"/>'
def nose(y, a=4.2, b=3, c=K): return el(50, y, a, b, c, f='') + el(49, y - 1, a * .35, b * .3, '#ffffff88', f='')
def blush(y, d=19): return two(d, y, 4.5, 3, '#ff5c7a55', f='')
ray = ''.join(el(50, 32, 8, 9, '#c9651b', f'transform="rotate({a} 50 55)"', '') for a in range(0, 360, 30))
FACES = {
 'cat': ('#ffb36b', '#f0563f', pa('M27 27l3 24 17-11zM73 27l-3 24-17-11z', '#fff1df') + pa('M31 34l2 12 8-6zM69 34l-2 12-8-6z', '#ffb0a8', '') + el(50, 58, 27, 24, '#fff1df') + eyes(56) + nose(64, 3, 2.2, '#ef5b6c') + smile(67, 4.5) + blush(65)),
 'dog': ('#8fd3ff', '#2f7bea', el(50, 56, 25, 26, '#e9b478') + two(25, 52, 8, 19, '#8b5730', turn=12) + el(50, 67, 14, 11, '#fff3e2') + eyes(51, 10) + nose(62, 5, 3.6) + smile(68, 5)),
 'fox': ('#6fe0c8', '#128a8f', pa('M25 26l5 28 19-14zM75 26l-5 28-19-14z', '#ef7328') + pa('M31 34l2 12 8-6zM69 34l-2 12-8-6z', '#53291c', '') + pa('M23 52q27-24 54 0-3 20-27 32-24-12-27-32z', '#ef7328') + '<path d="M22 54q19-1 28 17 9-18 28-17-4 20-28 32-24-12-28-32z" fill="#fff4e8"/>' + eyes(56, 13, 4.2) + nose(79, 4.4, 3.4)),
 'bear': ('#ffe07a', '#f59a1c', two(20, 35, 10, 10, '#8f5b38') + two(20, 36, 5, 5, '#d9a27a', f='') + el(50, 57, 28, 25, '#8f5b38') + el(50, 66, 13, 10, '#f0d2ad') + eyes(52) + nose(62) + smile(67, 4)),
 'panda': ('#b9ec8a', '#3da35d', two(20, 34, 10, 10, K) + el(50, 57, 28, 25, W) + two(12, 54, 7.5, 9.5, K, turn=-25, f='') + ''.join(el(50 + s * 11, 53, 3.4, 3.8, W, f='') + el(50 + s * 10.600, 53.5, 2.2, 2.5, '#111111', f='') for s in (-1, 1)) + nose(64) + smile(69, 4)),
 'bunny': ('#ffc3dd', '#e4589a', two(11, 32, 8, 21, W, turn=8) + two(11, 33, 3.6, 14, '#ffb3cf', turn=8, f='') + el(50, 63, 24, 21, W) + eyes(60, 10.5, 4.2) + nose(67, 2.8, 2.1, '#f0608a') + smile(70, 4) + blush(68, 17)),
 'lion': ('#9fc4ff', '#5a5be0', f'<g filter="url(#soft)">{ray}<circle cx="50" cy="55" r="25" fill="#c9651b"/></g>' + two(18, 40, 6, 6, '#f5bd55') + el(50, 57, 22, 21, '#f8c763') + el(50, 65, 10, 8, '#fff0d2') + eyes(54, 9, 4) + nose(62, 4.4, 3, '#7a3d1d') + smile(66, 4)),
 'frog': ('#d6b4ff', '#7a3fe0', two(15, 38, 11, 11, '#62c456') + el(50, 59, 30, 22, '#62c456') + two(15, 37, 7, 7, W, f='') + eyes(38, 14.5, 4) + f'<path d="M35 62q15 13 30 0" fill="none" stroke="{K}" stroke-width="2.4" stroke-linecap="round"/>' + blush(60, 21)),
 'penguin': ('#c5f1ff', '#38a4e8', el(50, 56, 28, 29, '#2c3550') + two(9.5, 55, 12.5, 14, W, f='') + el(50, 68, 18.5, 13, W, f='') + eyes(54, 9.5, 4) + pa('M45 62h10l-5 5z', '#ff9f1f') + blush(66, 16)),
 'owl': ('#ffc79a', '#b0486e', pa('M28 30l4 20 14-10zM72 30l-4 20-14-10z', '#7b5244') + el(50, 58, 27, 26, '#7b5244') + two(11.5, 53, 12, 12, '#f7e3c8') + eyes(53, 11, 6) + pa('M47 63h6l-3 6z', '#ffab2e')),
 'robot': ('#a9b8d6', '#43506f', '<path d="M50 32v-10" stroke="#e8eef6" stroke-width="3.500"/>' + el(50, 20, 5, 5, '#ff5a5f') + '<g filter="url(#soft)"><rect x="19" y="49" width="62" height="15" rx="6" fill="#93a4bb"/></g><g filter="url(#soft)"><rect x="25" y="31" width="50" height="50" rx="15" fill="#eef3f9"/></g><rect x="31" y="41" width="38" height="20" rx="10" fill="#1d2233"/>' + eyes(51, 9, 4, '#5df2d6') + '<path d="M42 71h16" stroke="#8b9ab0" stroke-width="3.500" stroke-linecap="round"/>'),
}
# the light comes from above: bright inside the top edge, dark inside the bottom one, and a soft shadow under each part
SOFT = '''<filter id="soft" x="-30%" y="-30%" width="160%" height="170%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="3.2" result="b"/>
<feOffset in="b" dy="-4.500" result="u"/><feComposite in="SourceAlpha" in2="u" operator="out" result="low"/><feFlood flood-color="#30104a" flood-opacity=".34"/><feComposite in2="low" operator="in" result="dark"/>
<feOffset in="b" dy="4" result="d"/><feComposite in="SourceAlpha" in2="d" operator="out" result="up"/><feFlood flood-color="#ffffff" flood-opacity=".5"/><feComposite in2="up" operator="in" result="lit"/>
<feGaussianBlur in="SourceAlpha" stdDeviation="2" result="s"/><feOffset in="s" dy="2.200" result="s2"/><feFlood flood-color="#200830" flood-opacity=".28"/><feComposite in2="s2" operator="in" result="shade"/>
<feMerge><feMergeNode in="shade"/><feMergeNode in="SourceGraphic"/><feMergeNode in="dark"/><feMergeNode in="lit"/></feMerge></filter>'''
for n, (top, low, face) in FACES.items():
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320" viewBox="0 0 100 100"><defs>{SOFT}<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{low}"/></linearGradient></defs><rect width="100" height="100" fill="url(#g)"/><g transform="translate(50 54) scale(1.1) translate(-50 -54)">{face}</g></svg>'
    open(f'{sys.argv[1]}/{n}.png', 'wb').write(bytes(resvg_py.svg_to_bytes(svg_string=svg)))
