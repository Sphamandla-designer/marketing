import numpy as np, wave
from scipy.signal import butter, sosfilt
sr=44100; DUR=45.0; N=int(sr*DUR); rng=np.random.default_rng(11)
L=np.zeros(N); R=np.zeros(N)
def add(sig,t,amp=1.0,pan=0.0):
    i=int(t*sr); n=min(len(sig),N-i)
    if n<=0 or i<0: return
    L[i:i+n]+=sig[:n]*amp*np.sqrt((1-pan)/2); R[i:i+n]+=sig[:n]*amp*np.sqrt((1+pan)/2)
def filt(x,lo=None,hi=None,order=2):
    if lo and hi: sos=butter(order,[lo,hi],'bandpass',fs=sr,output='sos')
    elif hi: sos=butter(order,hi,'lowpass',fs=sr,output='sos')
    else: sos=butter(order,lo,'highpass',fs=sr,output='sos')
    return sosfilt(sos,x)
def fade(x,a=0.01,r=0.05):
    x=x.copy(); na=int(a*sr); nr=int(r*sr); x[:na]*=np.linspace(0,1,na); x[-nr:]*=np.linspace(1,0,nr); return x
def reverb(x,decay=0.35,taps=(0.031,0.047,0.071,0.097,0.131)):
    y=np.concatenate([x,np.zeros(int(sr*0.6))]); out=y.copy()
    for k,d in enumerate(taps):
        n=int(d*sr); out[n:]+=y[:-n]*decay*(0.8**k); n2=int(d*2.3*sr); out[n2:]+=y[:-n2]*decay*0.4*(0.8**k)
    return out
def hz(m): return 440*2**((m-69)/12)
def marimba(f,dur=0.5,bright=0.35):
    t=np.arange(int(dur*sr))/sr
    return (np.sin(2*np.pi*f*t)*np.exp(-t*7)+bright*np.sin(2*np.pi*4*f*t)*np.exp(-t*22)+0.12*np.sin(2*np.pi*10*f*t)*np.exp(-t*45))*np.minimum(1,t/0.003)
def bell(f,dur=1.6):
    t=np.arange(int(dur*sr))/sr
    return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*d) for r,a,d in ((1,1,3.2),(2.0,.45,5),(3.01,.25,7),(4.2,.12,10)))*np.minimum(1,t/0.002)
def tick(f=2200,d=0.03):
    t=np.arange(int(d*sr))/sr; return np.sin(2*np.pi*f*t)*np.exp(-t*160)+filt(rng.standard_normal(len(t)),3000,8000)*np.exp(-t*300)*.5
def noise(d): return rng.standard_normal(int(d*sr))
# ---- 0-5 bakkie
n=int(5.4*sr); t=np.arange(n)/sr
rpm=np.where(t<3.1,46,46+38*np.clip((t-3.1)/1.6,0,1))
eng=np.sign(np.sin(2*np.pi*np.cumsum(rpm)/sr))*.5+filt(noise(5.4),None,260)*1.8
eng=filt(eng,None,380,3)*(1+.25*np.sin(2*np.pi*np.cumsum(rpm/2)/sr)); eng=fade(eng,.3,1.6)
add(eng,0,0.13)
road=fade(filt(noise(5.4),200,1800),.3,1.5)*np.where(t<3.1,.25,1); add(road,0,0.035)
for k in range(8):                      # indicator
    add(tick(1500 if k%2==0 else 1100,.04),0.25+k*0.36,0.3,0.3)
# radio (tinny)
for k,ch in enumerate(((64,67,71),(62,65,69),(60,64,67),(62,65,69))):
    m=int(.75*sr); tt=np.arange(m)/sr; s=sum(np.sin(2*np.pi*hz(c)*tt) for c in ch)*np.exp(-tt*3); add(filt(s,900,2600),0.1+k*.75,0.018,-0.5)
# whoosh
m=int(1.5*sr); tt=np.arange(m)/sr; wh=filt(noise(1.5),300,4000)*np.sin(np.pi*tt/1.5)**2*(1+.5*np.sin(2*np.pi*3*tt)); add(wh,3.5,0.2,0.3)
# paper flutters 5-7
for ts in (5.05,5.4,5.8,6.15,6.5,6.8):
    m=int(.12*sr); tt=np.arange(m)/sr; add(filt(noise(.12),1500,7000)*np.sin(np.pi*tt/.12),ts,0.07,rng.uniform(-.6,.6))
m=int(2.3*sr); tt=np.arange(m)/sr; add(filt(noise(2.3),200,1200)*np.sin(np.pi*tt/2.3),4.9,0.05)
# ---- hold music (clean loop then time-warped)
bpm=126; b=60/bpm; total=30.0; M=int(total*sr); hm=np.zeros(M+sr*3)
def ep(f,d):
    tt=np.arange(int(d*sr))/sr; return (np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*6)+.2*np.sin(2*np.pi*3*f*tt)*np.exp(-tt*9))*np.exp(-tt*3.2)*np.minimum(1,tt/.004)
prog=[(60,64,67,71),(57,60,64,67),(62,65,69,72),(55,59,62,65)]
mel=[76,79,81,79,76,74,72,74, 72,76,79,76,72,69,67,69, 77,81,84,81,77,76,74,76, 74,71,67,71,74,77,79,None]
tt0=0; i=0
while tt0<total:
    ch=prog[(i//8)%4]
    if i%8 in (0,3,6):
        for c in ch: s=ep(hz(c),.9); k=int(tt0*sr); hm[k:k+len(s)]+=s*.18
    if i%8 in (0,4): s=ep(hz(ch[0]-24),.6); k=int(tt0*sr); hm[k:k+len(s)]+=s*.3
    mn=mel[i%32]
    if mn: s=ep(hz(mn),.5); k=int(tt0*sr); hm[k:k+len(s)]+=s*.3
    if i%2==1: s=filt(noise(.04),6000,None)*np.exp(-np.arange(int(.04*sr))/sr*90); k=int(tt0*sr); hm[k:k+len(s)]+=s*.06
    tt0+=b/2; i+=1
hm=filt(hm,350,3200)      # tinny speaker
# warp: output time 6.2..26.0 ; speed 1 until 14, then drifts down with growing wow
T0,T1=6.2,26.0; n=int((T1-T0)*sr); to=np.arange(n)/sr+T0
droop=np.clip((to-14)/11,0,1)
speed=1-0.16*droop**1.5+ (0.004+0.035*droop)*np.sin(2*np.pi*(0.7+1.3*droop)*to)+0.02*droop*np.sin(2*np.pi*5.3*to)
speed*=np.where(to>24.6,np.clip(1-(to-24.6)/1.6,0.25,1),1)       # tape dying
pos=np.cumsum(speed)/sr*sr; idx=np.clip(pos,0,len(hm)-2); i0=idx.astype(int); fr=idx-i0
hold=hm[i0]*(1-fr)+hm[i0+1]*fr
env=np.ones(n); f=int(.9*sr); env[:f]=np.linspace(0,1,f)
duckoff=(to>18.0)&(to<22.0); env*=np.where(duckoff,0.0,1.0)
k=int(.08*sr); env=np.convolve(env,np.ones(k)/k,'same'); env[-int(.012*sr):]*=np.linspace(1,0,int(.012*sr))
add(hold*env,T0,0.30,0.0)
hold_keep=hold*env
# clock ticks 7-26 (fast in timelapse 14-18), paused 18-22
ts=7.0; k=0
while ts<25.9:
    if not (18.0<=ts<22.0): add(tick(2600 if k%2==0 else 2100,.025),ts,0.16,-0.4)
    ts+= (0.11 if 14.0<=ts<18.0 else 1.0); k+=1
# fluorescent hum
n=int(19*sr); t=np.arange(n)/sr; hum=(np.sin(2*np.pi*100*t)+.5*np.sin(2*np.pi*200*t)+.3*np.sin(2*np.pi*300*t))*(1+.15*(rng.random(n)>.9995))
e=np.ones(n); e[(t>11)&(t<15)]=0; k=int(.1*sr); e=np.convolve(e,np.ones(k)/k,'same'); add(fade(hum*e,.5,.02),7.0,0.012)
# foot taps
for ts in np.arange(10.35,12.1,0.3):
    m=int(.08*sr); tt=np.arange(m)/sr; add(np.sin(2*np.pi*110*tt)*np.exp(-tt*60)+filt(noise(.08),500,2500)*np.exp(-tt*90)*.4,ts,0.3,0.1)
# ---- office 18-22: pings stacking
room=fade(filt(noise(4.0),200,2500),.1,.1); add(room,18.0,0.03)
pings=[(18.15,88),(18.5,91),(18.8,84),(19.05,93),(19.3,88),(19.5,96),(19.7,86),(19.88,91),(20.05,95),(20.2,84),(20.34,98),(20.48,88),(20.6,93),(20.72,86),(20.84,96),(20.95,91),(21.06,100),(21.17,88),(21.28,95),(21.39,84),(21.5,98),(21.6,91),(21.7,96),(21.8,100),(21.9,103)]
for ts,mn in pings:
    s=bell(hz(mn),.5)+.6*np.concatenate([np.zeros(int(.07*sr)),bell(hz(mn+5),.5)])[:int(.5*sr)]
    add(reverb(s,.2),ts,0.11,rng.uniform(-.7,.7))
for k in range(2):   # phone ring
    m=int(.35*sr); tt=np.arange(m)/sr; add((np.sin(2*np.pi*1400*tt)+np.sin(2*np.pi*1750*tt))*(np.sin(2*np.pi*22*tt)>0)*fade(np.ones(m),.01,.02),20.0+k*.5,0.05,-0.6)
# footsteps of walk 23.2-25.2
for k,ts in enumerate(np.arange(23.45,25.3,0.32)):
    m=int(.07*sr); tt=np.arange(m)/sr; add(reverb(np.sin(2*np.pi*150*tt)*np.exp(-tt*70)+filt(noise(.07),1500,5000)*np.exp(-tt*120)*.5,.3),ts,0.3,-0.2+k*.12)
# door open creak 25.2, latch click 26.05
m=int(.5*sr); tt=np.arange(m)/sr; cr=np.sin(2*np.pi*np.cumsum(180+120*np.sin(2*np.pi*3*tt))/sr)*filt(noise(.5),100,900)*np.sin(np.pi*tt/.5); add(cr,25.25,0.25,0.5)
m=int(.25*sr); tt=np.arange(m)/sr; ck=np.sin(2*np.pi*95*tt)*np.exp(-tt*30)+filt(noise(.25),1200,6000)*np.exp(-tt*140); add(reverb(ck,.45),26.05,0.95,0.4)
# ---- rewind 29-31
n=int(2.05*sr); t=np.arange(n)/sr
rev=hold_keep[::-1]; pos=np.cumsum(np.linspace(3.0,9.0,n)); pos=pos[pos<len(rev)-2]; i0=pos.astype(int)
rw=np.zeros(n); rw[:len(i0)]=rev[i0]
squeal=np.sin(2*np.pi*np.cumsum(600+1800*(t/2.05)**1.5)/sr)*.15*(1+.5*np.sin(2*np.pi*31*t))
hiss=filt(noise(2.05),2000,9000)*.25*(1+.6*np.sin(2*np.pi*17*t))
add(fade(rw*1.6+squeal+hiss,.03,.04),29.0,0.42)
m=int(.12*sr); tt=np.arange(m)/sr; add(np.sin(2*np.pi*70*tt)*np.exp(-tt*35)+filt(noise(.12),800,4000)*np.exp(-tt*80),31.02,0.8)   # clunk
# ---- groove 31.15-44.6
beat=0.3; melody=[60,64,67,69,67,64,62,64, 60,64,67,72,69,67,64,62, 57,60,64,67,64,60,59,60, 55,59,62,67,65,62,59,62]; bass=[36,36,33,31]
tt0=31.15; i=0
while tt0<44.2:
    mn=melody[i%32]; acc=1.0 if i%4==0 else (0.75 if i%2==0 else 0.55)
    add(reverb(marimba(hz(mn+12),0.55),0.25),tt0,0.17*acc,0.35*np.sin(i*1.3))
    if i%8==0: add(marimba(hz(bass[(i//8)%4]),1.6,0.1),tt0,0.34,0)
    if i%8==4: add(marimba(hz(bass[(i//8)%4]+12),0.8,0.1),tt0,0.2,0)
    if tt0>=33.5 and i%2==1:
        s=filt(noise(.07),5000,None)*np.exp(-np.arange(int(.07*sr))/sr*60); add(s,tt0,0.07,0.4)
    if tt0>=38 and i%8==0:
        m=int(2.5*sr); t2=np.arange(m)/sr; root=bass[(i//8)%4]+24
        add(sum(np.sin(2*np.pi*hz(root+k)*t2) for k in (0,4 if root%12 in(0,7,5) else 3,7,12))*np.sin(np.pi*t2/2.5)**1.2,tt0,0.035,0)
    tt0+=beat; i+=1
for ts in (31.75,33.0,34.5,36.45):
    m=int(0.2*sr); t2=np.arange(m)/sr; add(np.sin(2*np.pi*(90+120*np.exp(-t2*40))*t2)*np.exp(-t2*26)+filt(noise(.2),2500,6000)*np.exp(-t2*180)*0.4,ts,0.5,0)
# ---- THE DING (sound logo): bright two-note
def ding(): 
    a=bell(hz(88),1.8); b2=np.concatenate([np.zeros(int(.16*sr)),bell(hz(84),1.8)]); n=max(len(a),len(b2)); o=np.zeros(n); o[:len(a)]+=a; o[:len(b2)]+=b2*.9; return reverb(o,.4)
add(ding(),38.25,0.5,0); add(ding(),41.7,0.32,0)
for mn,a in ((48,0.3),(60,0.22),(64,0.16),(67,0.16),(72,0.2)): add(reverb(marimba(hz(mn),1.6,0.25),0.4),44.3,a,0)
add(bell(hz(96),1.2),44.3,0.12,0)
# ---- VO
w=wave.open('vo.wav'); vo=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768
segs=[(0.0,2.93,0.15),(3.44,6.43,18.3),(7.1,9.17,26.65),(9.84,14.29,31.15),(14.58,16.61,35.8),(16.98,19.08,38.55),(19.44,22.8,41.5)]
music=np.stack([L,R],1); voL=np.zeros(N); duck=np.ones(N)
for a,b_,t0 in segs:
    s=vo[int(a*sr):int(b_*sr)].copy(); f=int(0.03*sr); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    i=int(t0*sr); m=min(len(s),N-i); voL[i:i+m]+=s[:m]
    j0=max(0,i-int(.15*sr)); j1=min(N,i+len(s)+int(.2*sr)); duck[j0:j1]=0.6
k=int(0.12*sr); duck=np.convolve(duck,np.ones(k)/k,'same')
voL=voL/np.max(np.abs(voL))*0.93
mix=music*duck[:,None]+voL[:,None]*0.9
s0,s1=int(26.45*sr),int(26.6*sr); mix[s0:s1]*=0.3
mix[-int(0.3*sr):]*=np.linspace(1,0,int(0.3*sr))[:,None]
mix=np.tanh(mix*1.25)/np.tanh(1.25)*0.97
out=(np.clip(mix,-1,1)*32767).astype(np.int16)
ww=wave.open('audio.wav','wb'); ww.setnchannels(2); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes(out.tobytes()); ww.close()
print('ok rms',np.sqrt((mix**2).mean()))
