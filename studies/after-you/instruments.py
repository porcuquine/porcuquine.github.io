"""The instruments and room for After You. All excitations are made here."""
import numpy as np
from scipy import signal as sig
from functools import lru_cache

SR = 44100
tau = 2*np.pi
sin, cos, exp = np.sin, np.cos, np.exp

def clock(size):
    return np.arange(round(SR*size))/SR

def hz(p):
    return 440 * 2**((p-69)/12)

def rng(seed):
    return np.random.default_rng(seed)

@lru_cache(None)
def coeff(low, high, order):
    if low and high:
        f, how = [low, high], 'bandpass'
    elif low:
        f, how = low, 'highpass'
    else:
        f, how = high, 'lowpass'
    return sig.butter(order, f, btype=how, fs=SR, output='sos')

def filt(x, low=0, high=0, order=2):
    return sig.sosfilt(coeff(low, high, order), x, axis=0)

def puff(t, r, low, high):
    return filt(r.standard_normal(t.shape),low,high)*np.sqrt(SR/(2*(high-low)))

def smooth(t,r,rate):
    return np.interp(t, np.arange(int(t[-1]*rate)+2)/rate,r.normal(size=int(t[-1]*rate)+2))

def phase(f):
    return np.cumsum(f)*(tau/SR)

def env(t, a, length, tail):
    return -np.expm1(-t/a) * exp(-np.maximum(0,t-length)/tail)

def peak(x,f,q,db):
    # A broad resonant peak in a soundboard or speaker.
    a = 10**(db/40)
    w = tau*f/SR
    b = sin(w)/(2*q)
    return sig.lfilter([1+b*a,-2*cos(w),1-b*a],[1+b/a,-2*cos(w),1-b/a],x)

def pitch(p,prev,t,d,v,marks,r,kind):
    wind = kind == 'air'
    note = np.full(len(t),p+r.normal(0,.042 if wind else .022))
    if '/' in marks and prev:
        slide = min(.117, .028+.012*abs(prev-p),d*.54)
        note += (prev-p)*.5*(1+cos(np.pi*np.minimum(1,t/slide)))
    elif '~' in marks:
        note -= (1.93 if not wind else 1.13)*exp(-(t/min(.122,d*.43))**2)
    elif wind:
        note -= (.11+.15*v)*exp(-t/.025)
    else:
        note += .084*v*exp(-t/.042)
    if '^' in marks:
        note += np.interp(t/d,[0,.17,.32,.40,.68,.84,1],[0,0,1.42,2.04,2,.1,0])
    if '>' in marks:
        note -= 2.4*np.clip((t-d*.73)/(.27*d+.066),0,1)**2
    vib = (.17 if wind else .19) * (1.5 if '*' in marks else 1)
    delay = .155 if wind else .20
    note += vib * np.clip((t-delay)/.24,0,1)*sin(tau*t*r.uniform(4.55,5.8)+2*t*t+.18*smooth(t,r,7))
    note += (.043 if wind else .009)*smooth(t,r,32)
    return hz(note)

def wire(p,d,v,m,prev,r):
    # Inharmonic kicked string. A triangular initial displacement and a pickup
    # at a different point on the string each cut their own spectral notches.
    t=clock(d+.42)
    f=pitch(p,prev,t,d,v,m,r,'wire')
    ph=phase(f)
    pick,pickup = r.uniform(.136,.214),.208
    a=1 if '/' not in m else .38
    z=0
    for k in range(1,min(int(10500/hz(p)),20)+1):
        amp = sin(np.pi*pick*k)*sin(np.pi*pickup*k)/(k**(1.44-.28*v))
        decay = (1.62+.098*k**1.83)*(hz(p)/350)**.37
        z += amp*exp(-t*decay)*sin(ph*k*np.sqrt(1+.000048*k*k))
    z += .056*a*puff(t,r,1800,6500)*exp(-t/.016)
    z += .28*a*exp(-t/.022)*sin(ph*1.995)
    z += .145*exp(-t/.12)*sin(ph*1.004+.5)
    z += .085*a*exp(-t/.045)*sin(ph*2.82+1.9*sin(3.98*ph))
    z *= (.95+.1*sin(t*32+.7)*exp(-t*9))
    z *= env(t,.00087 if a==1 else .009,d,.057)*v
    return z

def amp(x,drive):
    # Soft asymmetrical clipping before a small, dark cabinet.
    z=peak(filt(x,110,6200),610,.86,1.1)
    z=np.tanh((1.21+drive)*z+.116)-np.tanh(.116)
    z=peak(peak(z,310,1.26,3.4),1580,1.06,-2.8)
    return filt(z,138,4440,3)*.43

def air(p,d,v,m,prev,r):
    # Unsteady pressure feeding an asymmetric, brightening reed. The vibrating
    # air column shares a slowly moving formant with the breath noise.
    leg='/' in m
    t=clock(d+.39)
    f=pitch(p,prev,t,d,v,m,r,'air')
    ph=phase(f)+r.uniform(-3,3)
    b=puff(t,r,380,6700)
    jitter=puff(t,r,125,1360)
    pressure=env(t,.012 if leg else .023,d,.048)*(1+.036*smooth(t,r,17)+.013*smooth(t,r,48))
    pressure*= v*(.76+.23*exp(-t/.07)+.26*sin(np.pi*np.minimum(t/d,1)))
    pressure*= 1+.029*sin(t*5.3*tau)*np.clip((t-.20)*4,0,1)
    if d>.33:
        pressure*= 1-.11*np.clip((t/d-.75)*4,0,1)
    ph+=.014*jitter+.009*b
    form = r.uniform(930,1230)+260*(v-.8)
    body=0
    for k in range(1,min(int(9200/hz(p)),21)):
        h=k*hz(p)
        colour=.56+1.21*exp(-((h-form)/410)**2)+.65*exp(-((h-2520)/660)**2)
        odd=1 if k%2 else .57
        strength=1 if k==1 else colour*odd*k**(-1.155)
        body += strength*sin(ph*k+.45*k+.33*sin(k*1.74))*np.power(np.clip(pressure,.0,1.35),.124*k)
    body += (.055+.038*exp(-t/.13))*b+.047*jitter
    body += .092*puff(t,r,1120,1950)
    if not leg:
        body+=.21*exp(-t/.031)*b
    return .52*pressure*np.tanh(body*.87)*(350/hz(p))**.2

def tine(p,d,v,m,prev,r):
    t=clock(d+1.35)
    f=hz(p)*2**(r.normal(0,.015)/12)
    ph=t*tau*f
    strike=1.5*v*v*exp(-t/.13)+.17*exp(-t/.9)
    z=sin(ph+strike*sin(2.008*ph)+.21*v*exp(-t/.09)*sin(6.79*ph))
    z+=.27*sin(2*ph+.13*sin(ph))*exp(-t*.69)
    z+=.23*sin(ph*1.003-.15)+.06*sin(4.013*ph)*exp(-t*6)
    z+=.028*puff(t,r,500,2500)*exp(-t/.022)
    return np.tanh(z*.89)*v*env(t,.003,d,.17)*exp(-t*(.74+.001*f))*.53

def felt(p,d,v,m,prev,r):
    t=clock(d+1.5)
    ph=t*tau*hz(p)
    z=0
    for k in range(1,8):
        z+=sin(ph*k*(1+r.normal(0,.0019))+.3*k)*exp(-t*.21*k)*k**-1.88
    return z*env(t,.30,d,.32)*v*.38

def bass(p,d,v,m,prev,r):
    t=clock(d+.25)
    ph=phase(pitch(p,prev,t,d,v,m,r,'bass'))
    z=sin(ph+.56*v*exp(-t/.105)*sin(ph))+.44*sin(ph*2.0002+.27)*exp(-t*1.96)
    z+=.20*sin(ph*3.001+.5)*exp(-t*3.2)+.09*sin(ph*4.003)*exp(-t*6)
    z+=.043*puff(t,r,640,2400)*exp(-t/.018)
    return .76*np.tanh(z*1.14)*v*env(t,.003,d,.026)*exp(-.71*t)

def drum(k,d,v,r):
    t=clock(d)
    if k=='K':
        x=sin(phase(49+86*exp(-t/.019)+37*exp(-t/.004)))
        x+=.14*puff(t,r,1600,4900)*exp(-t/.007)
        z=np.tanh(1.54*x)*exp(-t/.099)
    elif k in 'Sg':
        pitch=r.uniform(165,192) if k=='S' else r.uniform(202,252)
        ph=phase(pitch+65*exp(-t/.022))
        shell=sin(ph)+.48*sin(ph*1.624)+.22*sin(ph*2.22)
        snap=puff(t,r,1600,11200)
        z=.68*shell*exp(-t/.051)+.32*puff(t,r,680,4500)*exp(-t/.072)
        z+=snap*(.198*exp(-t/.086)+.24*exp(-t/.014))
        z*=.72+.22*v
        z=np.tanh(z*1.36)
    elif k in 'hHoC':
        # Edge, bell, and a diffused noisy tail.
        tail={'h':.031,'H':.055,'o':.146,'C':.56}[k]
        z = 0
        for _ in range(17):
            z+=sin(tau*t*r.uniform(4900,13500))*exp(-t/(tail*r.uniform(.3,1.55)))
        z*=.030
        z+=.20*puff(t,r,7300,15000)*exp(-t/tail)
        z+=.075*puff(t,r,3100,7600)*exp(-t/(tail*.66))
    elif k=='r':
        z=.19*puff(t,r,1490,7800)*exp(-t/.017)
        for f,a in [(479,.4),(889,.64),(1850,.4),(2538,.25),(3060,.41)]:
            z+=a*sin(t*tau*f*r.uniform(.98,1.03))*exp(-t*r.uniform(28,98))
    elif k=='s':
        z=.18*puff(t,r,5600,13400)*np.exp(-((t-.037)/.025)**2)
    elif k=='w':
        z=.11*puff(t,r,1400,9700)*sin(np.pi*t/d)**2
    elif k=='t' or k=='T':
        ph=phase((112 if k=='t' else 149)+40*exp(-t/.056))
        z=(sin(ph)+.47*sin(ph*1.58)+.27*sin(ph*2.09))*exp(-t/.12)
        z+=.16*puff(t,r,570,3150)*exp(-t/.023)
    else:
        raise ValueError(k)
    return v*z*env(t,.00036,d*.81,d*.04)

voices={'wire':wire,'air':air,'tine':tine,'felt':felt,'bass':bass}
