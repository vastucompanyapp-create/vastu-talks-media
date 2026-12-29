import numpy as np, sys, wave
SR = 44100

def drone(dur, root=138.59):  # C#3, tanpura-like
    t = np.arange(int(dur*SR))/SR
    s = np.zeros_like(t)
    # pa (fifth), sa, sa', sa  plucked cycle every 2s, with harmonics
    notes = [root*1.5, root*2, root*2, root]
    for k in range(int(dur/0.5)+1):
        f = notes[k % 4]; st = k*0.5
        idx = t >= st
        tt = t[idx]-st
        env = np.exp(-tt*1.1)
        tone = sum((0.55/h)*np.sin(2*np.pi*f*h*tt + 0.3*np.sin(2*np.pi*0.7*tt)) for h in range(1,7))
        s[idx] += 0.10*env*tone
    s += 0.04*np.sin(2*np.pi*root*t)*(0.7+0.3*np.sin(2*np.pi*0.25*t))
    return s

def bell(t0, f, amp, dur_total):
    n = int(dur_total*SR); out = np.zeros(n)
    st = int(t0*SR); L = min(n-st, int(3.5*SR))
    tt = np.arange(L)/SR
    sig = sum(a*np.sin(2*np.pi*f*r*tt)*np.exp(-tt*d) for r,a,d in [(1,1,1.6),(2.76,.45,3),(5.4,.25,5),(8.9,.12,8)])
    out[st:st+L] = amp*sig*np.minimum(1, tt/0.004)
    return out

def pop(t0, amp, dur_total, f=880):
    n = int(dur_total*SR); out = np.zeros(n)
    st = int(t0*SR); L = int(0.12*SR); tt = np.arange(L)/SR
    out[st:st+L] = amp*np.sin(2*np.pi*(f+600*np.exp(-tt*40))*tt)*np.exp(-tt*35)
    return out

def build(kind):
    if kind == 'reel':
        D = 18.0; s = drone(D)
        for t0,f,a in [(0.7,1108.7,.22),(3.9,None,.18),(6.2,1661.2,.2),(10.3,1108.7,.18),(11.0,None,.16),(11.8,1396.9,.18),(14.4,1108.7,.24),(14.45,1661.2,.14),(15.4,2217.5,.16)]:
            s += pop(t0,a,D) if f is None else bell(t0,f,a,D)
        for k in range(5): s += pop(4.8+k*0.28, .05, D, f=1400)
    elif kind == 'quiz':  # 22 s, matches reel-quiz.html
        D = 22.0; s = drone(D)
        s += bell(0.3,1108.7,.24,D) + bell(0.35,1661.2,.12,D)
        for k in range(4): s += pop(3.2+k*0.3,.14,D,f=900+k*120)
        for k in range(5): s += pop(5.0+k,.09,D,f=1500)
        s += bell(10.1,1108.7,.26,D) + bell(10.15,1661.2,.16,D) + bell(11.0,2217.5,.14,D)
        for tt in (14.7,15.6,16.5): s += pop(tt,.14,D,f=1100)
        s += bell(18.7,1108.7,.24,D) + bell(18.75,1661.2,.14,D) + bell(19.4,2217.5,.14,D)
    elif kind == 'quiz20':  # 20 s, matches reel-quiz20.html
        D = 20.0; s = drone(D)
        s += bell(0.2,1108.7,.24,D) + bell(0.25,1661.2,.12,D)
        for k in range(4): s += pop(2.75+k*0.25,.14,D,f=900+k*120)
        for k in range(5): s += pop(3.8+k,.09,D,f=1500)
        s += bell(8.9,1108.7,.26,D) + bell(8.95,1661.2,.16,D) + bell(9.6,2217.5,.14,D)
        for tt in (12.85,13.6,14.35): s += pop(tt,.14,D,f=1100)
        s += bell(16.7,1108.7,.24,D) + bell(16.75,1661.2,.14,D) + bell(17.3,2217.5,.14,D)
    elif kind == 'checklist':  # 23.5 s, matches reel-checklist.html
        D = 23.5; s = drone(D)
        s += bell(0.2,1108.7,.24,D) + bell(0.25,1661.2,.12,D) + pop(0.95,.12,D,f=1000)
        for k in range(5):
            t0 = 2.6+k*2.4; s += pop(t0+0.05,.14,D,f=900+k*100) + bell(t0+0.25,[1108.7,1244.5,1396.9,1661.2,1864.7][k],.16,D)
        for k in range(5): s += pop(14.75+k*0.35,.12,D,f=1100+k*80)
        s += bell(17.5,1396.9,.16,D)
        s += bell(19.95,1108.7,.24,D) + bell(20.0,1661.2,.14,D) + bell(20.6,2217.5,.14,D)
    elif kind == 'myth':  # 21 s, matches reel-myth.html
        D = 21.0; s = drone(D)
        s += bell(0.2,1108.7,.24,D) + bell(0.25,1661.2,.12,D) + pop(0.95,.12,D,f=1000)
        for k in range(3):
            t0 = 2.6+k*4.0; s += pop(t0+0.05,.14,D,f=900+k*100) + pop(t0+1.5,.12,D,f=1300) + bell(t0+1.8,[1108.7,1396.9,1661.2][k],.2,D)
        s += bell(14.7,1244.5,.16,D)
        s += bell(17.5,1108.7,.24,D) + bell(17.55,1661.2,.14,D) + bell(18.2,2217.5,.14,D)
    elif kind == 'myth17':  # 17 s, matches reel-myth17-bedroom.html
        D = 17.0; s = drone(D)
        s += bell(0.05,1108.7,.24,D) + bell(0.1,1661.2,.12,D)
        for k in range(3):
            t0 = 1.6+k*3.6; s += pop(t0+0.05,.14,D,f=900+k*100) + pop(t0+1.3,.12,D,f=1300) + bell(t0+1.55,[1108.7,1396.9,1661.2][k],.2,D)
        s += bell(12.5,1244.5,.16,D)
        s += bell(15.05,1108.7,.24,D) + bell(15.1,1661.2,.14,D) + pop(16.0,.12,D,f=1300)
    elif kind == 'countdown':  # 22 s, matches reel-countdown.html
        D = 22.0; s = drone(D)
        s += bell(0.2,1108.7,.24,D) + bell(0.25,1661.2,.12,D) + pop(0.95,.12,D,f=1000)
        for k in range(3):
            t0 = 2.6+k*4.5; s += pop(t0+0.05,.16,D,f=1200-k*150) + bell(t0+1.9,[1108.7,1396.9,1661.2][k],.2,D)
        s += bell(16.2,1244.5,.16,D)
        s += bell(19.0,1108.7,.24,D) + bell(19.05,1661.2,.14,D) + bell(19.7,2217.5,.14,D)
    elif kind == 'quiz16':  # 16 s, matches reel-quiz16-locker.html
        D = 16.0; s = drone(D)
        s += bell(0.05,1108.7,.24,D) + bell(0.1,1661.2,.12,D)
        for k in range(3): s += pop(1.65+k*0.25,.14,D,f=900+k*120)
        for k in range(3): s += pop(5.0+k,.11,D,f=1500)
        s += bell(8.0,1108.7,.26,D) + bell(8.05,1661.2,.16,D) + bell(8.7,2217.5,.14,D)
        for tt in (11.6,12.3): s += pop(tt,.14,D,f=1100)
        s += bell(14.0,1108.7,.24,D) + bell(14.05,1661.2,.14,D) + pop(15.1,.12,D,f=1300)
    elif kind == 'chat21':  # 21 s, matches reel-chat21.html
        D = 21.0; s = drone(D)
        s += bell(0.2,1108.7,.24,D) + bell(0.25,1661.2,.12,D) + pop(0.9,.12,D,f=1000)
        s += pop(3.4,.16,D)
        for k in range(5): s += pop(4.2+k*0.28, .05, D, f=1400)
        s += bell(5.7,1661.2,.2,D)
        for k in range(3): s += pop(10.0+k*1.2,.14,D,f=1000+k*120) + bell(10.2+k*1.2,[1108.7,1396.9,1661.2][k],.14,D)
        s += bell(14.0,1108.7,.18,D) + pop(14.6,.14,D) + bell(15.3,1396.9,.16,D)
        s += bell(17.7,1108.7,.24,D) + bell(17.75,1661.2,.14,D) + bell(18.5,2217.5,.14,D)
    elif kind == 'chat16':  # 16 s, matches reel-chat16-masterbed.html
        D = 16.0; s = drone(D)
        s += bell(0.05,1108.7,.24,D) + bell(0.1,1661.2,.12,D)
        s += pop(1.9,.16,D) + pop(2.4,.14,D,f=1100)
        for k in range(5): s += pop(3.2+k*0.28, .05, D, f=1400)
        s += bell(4.6,1661.2,.2,D)
        s += bell(8.4,1108.7,.2,D) + bell(9.0,1396.9,.18,D) + pop(10.6,.14,D,f=1100) + pop(12.2,.14,D,f=1300)
        s += bell(14.0,1108.7,.24,D) + bell(14.05,1661.2,.14,D) + pop(14.7,.12,D,f=1300)
    else:
        D = 8.0; s = drone(D)
        for i in range(9): s += pop(0.3+i*0.08, .06, D, f=700+i*60)
        for k,tt in enumerate([1.6,1.85,2.1,2.35,2.6]): s += pop(tt,.06,D,f=1000+k*100)
        s += bell(2.85,1108.7,.26,D) + bell(2.88,1661.2,.14,D) + bell(3.3,1396.9,.14,D) + bell(4.6,1661.2,.12,D)
    t = np.arange(len(s))/SR
    fade = np.minimum(1, t/0.6) * np.minimum(1, (D-t)/0.8)
    s *= fade
    s = s/np.max(np.abs(s))*0.85
    st = np.stack([s, np.roll(s, int(0.012*SR))*0.95], 1)  # slight stereo width
    return (st*32767).astype(np.int16)

kind, out = sys.argv[1], sys.argv[2]
a = build(kind)
with wave.open(out,'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
