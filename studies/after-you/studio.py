"""Schedule the score, mix the stereo instruments and print a 24-bit master."""
import re
import subprocess

import numpy as np
from scipy import signal as sig
from scipy.io import wavfile

from instruments import SR, tau, env, exp, sin, clock, filt, rng, voices, drum, amp

def pitch(n):
    note,acc,octave=re.fullmatch(r"([A-G])([#b]?)(-?\d)",n).groups()
    return 12*(int(octave)+1)+dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[note]+{'':0,'#':1,'b':-1}[acc]

def stereo(x,pan):
    return x[:,None]*np.sqrt([1-pan,1+pan])

def echo(x,t):
    n=round(t*SR)
    return np.pad(x[:-n],[(n,0)]+[(0,0)]*(x.ndim-1))

def room(x):
    r=rng(1736)
    t=clock(2.64)
    h=filt(r.standard_normal((len(t),2)),220,6300)
    tail=exp(-t*3.2)*env(t,.052,2.5,.01)
    h=h*tail[:,None]+filt(h,0,2700)*exp(-t*2.6)[:,None]
    h[:int(.026*SR)]=0
    h*=.83/np.sqrt(np.sum(h[:,0]**2))
    for i in range(18):
        h[int(r.uniform(.015,.073)*SR),i%2]+=r.uniform(.07,.22)*r.choice([-1,1])
    return sig.oaconvolve(x,h.astype('f'),axes=0)[:len(x)]

def compress(x,amount):
    # Approximate linked stereo detector at 1 kHz.
    size=len(x)//44
    level=np.max(abs(x[:size*44].reshape(size,-1)),axis=1)
    ahead=np.maximum(level,np.roll(level,-1))
    z=sig.lfilter([.08],[1,-.92],ahead)
    z=sig.lfilter([.06],[1,-.94],np.maximum(z,sig.lfilter([.009],[1,-.991],z)*1.34))
    gain=np.minimum(1,(amount/(z+.00001))**.52)
    return (x*np.interp(np.arange(len(x))/44,np.arange(size),gain)[:,None]).astype('f')

class Studio:
    def __init__(self):
        self.at=.37
        self.cues={}
        self.events=[]
        self.r=rng(412)
        self.prev={}
        self.e=.29
        self.level=1
    def label(self,s):
        self.cues[s]=self.at
    def begin(self,bpm,level=1):
        self.e=30/bpm
        self.level=level
    def when(self,x):
        # A small lilt within the eighth, independent of the length of the bar.
        return self.at+(x+.054*(1-np.cos(tau*x))*.5)*self.e
    def advance(self,n):
        self.at+=self.e*n
    def add(self,k,x,n,d,v,m='',pan=0):
        if n=='_':return
        p=pitch(n) if isinstance(n,str) else n
        t=self.when(x)
        length=max(.042,self.when(x+d)-t)
        t+=self.r.normal(0,.007)+{'air':.018,'wire':.003,'bass':-.005,'tine':.009}.get(k,0)
        v*=self.level*self.r.uniform(.943,1.05)
        self.events.append((k,t,p,length,v,m,self.prev.get(k),pan,int(self.r.integers(2**31))))
        self.prev[k]=p
    def line(self,k,s,v=1):
        for item in s.split():
            x,n,d=item.split(':')
            p=re.search('[A-G][#b]?[0-9]',n)[0]
            self.add(k,float(x),p,float(d),v*(1.22 if '!' in n else .67 if '?' in n else 1),n)
    def chord(self,x,notes,d,v=.65,kind='tine',roll=.035):
        notes=notes.split()
        for i,n in enumerate(notes):
            pos=i/(len(notes)-1)-.5
            delay=i*roll
            self.add(kind,x+delay,n,d-delay,v*(1+.18*pos),pan=pos*.82+self.r.uniform(-.16,.16))
    def kit(self,s,v=1):
        for event in s.split():
            k=event[0]
            at,vel=event[1:].split(':')
            self.add(k,float(at),0,{'C':9,'w':1.84,'s':.48,'o':2.9,'K':2,'S':2.5,'g':1,'T':2,'t':2}.get(k,.96),v*float(vel),pan={'s':-.44,'C':.51,'H':.28,'h':.26,'o':.32,'T':-.3,'t':.2,'r':-.27,'w':-.29}.get(k,0))
    def render(self, out, parts=None):
        N=round((self.at+4.6)*SR)
        print(self.cues, self.at, len(self.events),flush=True)
        b={k:np.zeros((N,2),'f') for k in ['tine','felt','dr','hh','wire','air','bass']}
        for k,t,p,d,v,m,prev,pan,seed in self.events:
            start=int(t*SR)
            if k in voices:
                sig1=voices[k](p,d,v,m,prev,rng(seed))
                target=k
            else:
                sig1=drum(k,d,v,rng(seed))
                target='hh' if k in 'hHoswC' else 'dr'
            y=b[target][start:start+len(sig1)]
            y+=stereo(sig1[:len(y)],pan)
        for k,x in b.items():
            print(k,round(float(np.max(abs(x))),3),round(float(np.std(x)),3),flush=True)
        t=np.arange(N)/SR
        q=self.cues
        drive=np.interp(t,[0,q['open'],q['low'],q['sparks'],q['cross'],q['stop'],self.at],
                        [.12,.27,.39,1.68,1.04,.45,.08])
        w=amp(b.pop('wire')[:,0],drive)
        w=stereo(w,-.32).astype('f')
        a=stereo(filt(b.pop('air')[:,0],140,7200),.29).astype('f')
        keys=filt(b.pop('tine'),124,6700).astype('f')
        keys*=1+.105*sin(t[:,None]*tau*3.32+np.array([0,3]))
        felt=b.pop('felt')
        for j in [0,1]:
            felt[:,j]=np.interp(t+.002*sin(t*tau*.37+j*3),t,felt[:,j])
        low=filt(b.pop('bass'),33,3300).astype('f')
        dr=b.pop('dr')
        hats=b.pop('hh')
        w*=.689
        a*=.528
        keys*=.396
        felt*=.33
        low*=.431
        dr*=.48
        hats*=.26
        # Hand the foreground back and forth, then bring them level for the crossing.
        def ride(bus,points):
            positions,db=zip(*points)
            bus*=10**(np.interp(t,positions,db)[:,None]/20)
        ride(w,[(0,-1.3),(4.05,-.2),(4.6,-2.9),(7.2,0),(24,0),(25,-1.85),(32,-1.5),
                (34,-.75),(40,-.65),(55,.5),(58,-3),(72,-1.3),(86,-1.2),(88,.75),
                (105,.35),(107,-.45),(120,0),(122,-1.4),(134,-.5),(148,0),(163,-1.75)])
        ride(a,[(0,-1.8),(7,-.3),(10,-1.3),(24,-1),(25,.6),(37,.7),(44,0),(57,0),
                (62,-2.8),(68,-.8),(75,.65),(86,.65),(88,-1.6),(97,-1),(103,.5),
                (121,.46),(123,-2.1),(132,-.74),(140,.25),(151,-.3),(163,-2.3)])
        ride(dr,[(0,1.5),(5,1),(8.5,-1.2),(24,-.35),(40,.7),(58,.2),(69,-.85),
                 (87,-.3),(93,.6),(108,0),(119,.8),(132,0),(143,-.36),(152,-2)])
        # A few short reflections off the opposite wall.
        voices_bus=w+a
        delay=filt(echo(w[:,::-1],.142)*.19+echo(a[:,::-1],.094)*.117+echo(voices_bus[:,::-1],.416)*.091,410,4100).astype('f')
        wet=room(.39*w+.413*a+.26*keys+.4*felt+.149*dr+.16*hats+.51*delay)
        ride(wet,[(0,.6),(10,-.3),(38,0),(58,.5),(60,2.6),(70,-.4),(110,-.8),(120,.2),
                  (124,2.7),(133,0),(151,.1),(163,3.5)])
        if parts is not None:
            parts.mkdir(parents=True, exist_ok=True)
            for name, samples in [("wire", w), ("air", a), ("bass", low), ("keys", keys),
                                  ("felt", felt), ("kit", dr), ("metal", hats), ("room", wet + delay)]:
                wavfile.write(parts / (name + ".wav"), SR, samples.astype("float32"))
        mix=voices_bus+delay+keys+felt+low+dr+hats+wet
        mix=filt(mix,28,17500).astype('f')
        ride(mix,[(0,-.5),(7,-2),(8.66,-1.15),(24,-.8),(40,.46),(57,.6),(58,-1.3),(64,-2.5),
                  (68,-1.6),(84,-.63),(88,.49),(105,.96),(108,-1.25),(117,.1),(121.9,1),
                  (122.4,-2.1),(129,-1.27),(134,.1),(145,.36),(151,-.1),(161,-1.56)])
        mix=compress(mix,.74)
        mix=np.tanh(mix*.94)
        mix*=.872/np.max(abs(mix))
        mix[-SR:]*=np.linspace(1,0,SR)[:,None]
        print('rms',np.std(mix),flush=True)
        subprocess.run(['ffmpeg','-loglevel','error','-n','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0','-c:a','pcm_s24le','-metadata','title=After You','-metadata','artist=Codex',out],input=mix.tobytes(),check=True)
