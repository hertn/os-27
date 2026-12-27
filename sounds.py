"""Makes the sounds from sine waves, no recordings: uv run --no-project --with numpy python sounds.py"""
import wave, numpy as np
R = 44100

def save(name, tones, step, swell, peak):
    """tones: (Hz, loudness). swell: how loud it is every `step` seconds, joined smoothly."""
    swell = np.array([0, *swell, 0]); t = np.arange(int(R * step * (len(swell) - 1))) / R
    at = t / step; i = at.astype(int); f = (1 - np.cos(np.pi * (at - i))) / 2
    s = sum(a * np.sin(2 * np.pi * hz * t) for hz, a in tones) * (swell[i] * (1 - f) + swell[i + 1] * f)
    with wave.open(name, 'wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(R); o.writeframes((s / np.abs(s).max() * peak * 32767).astype('<i2').tobytes())

# every move, both ways: one soft round note
save('move.wav', [(404, 1)], .01, [.18, .36, .59, .92, .77, .5, .28, .14, .05], .7)
# OK: a low soft chord that swells and fades
save('open.wav', [(203.1, .88), (241.4, .65), (306.9, .1), (363.9, 1)], .04,
     [.19, .33, .67, .97, .96, .97, 1, 1, .82, .76, .69, .67, .56, .53, .41, .37, .3, .26, .23, .18, .12, .06], .7)
# Back: the same, lower
save('back.wav', [(180.8, 1), (215.7, .85), (273.2, .06), (324, .48)], .04,
     [.2, .47, .8, .94, 1, .85, .97, .73, .64, .65, .5, .56, .5, .45, .46, .34, .34, .3, .24, .24, .19, .18, .16, .14, .07], .7)
