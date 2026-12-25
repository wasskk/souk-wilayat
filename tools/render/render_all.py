from lib import *;from PIL import Image;from multiprocessing import Pool;import math,time,sys
OUT=str(__import__('pathlib').Path(__file__).resolve().parents[2]/'img')+'/'
def job(a):
    k,args,kw=a;return k,R(*args,**kw)
def sheet(jobs,cols,rows,w,h):
    A=np.zeros((rows*h,cols*w,4),np.uint8);M=np.zeros((rows*h,cols*w),np.uint8)
    for (c,r),(o,m) in pool.imap_unordered(job,jobs):A[r*h:r*h+h,c*w:c*w+w]=o;M[r*h:r*h+h,c*w:c*w+w]=m
    return A,M
def save(A,n,q=86):Image.fromarray(A,'RGBA').save(OUT+n+'.webp',quality=q,alpha_quality=92,method=5)
def mask(M,n):
    o=np.zeros(M.shape+(4,),np.uint8);o[...,:3]=255;o[...,3]=M;Image.fromarray(o,'RGBA').save(OUT+n+'.webp',quality=60,alpha_quality=90,method=5)
if __name__=='__main__':
    pool=Pool(2);t=time.time();TAU=2*math.pi;which=sys.argv[1]
    if which=='a':
        for n,a in(('camel',0),('gold',1)):
            A,M=sheet([((f,d),(0,a,f/8*TAU,d*TAU/8,144,124,36),dict(cz=1.02,ss=2)) for d in range(8) for f in range(8)],8,8,144,124);save(A,n);
            if a==0:mask(M,'camelm')
            print(n,time.time()-t,flush=True)
    else:
        A,M=sheet([((f,d),(1,0,f/8*TAU,d*TAU/8,72,92,36),dict(cz=.92,ss=2)) for d in range(8) for f in range(8)],8,8,72,92);save(A,'man');mask(M,'manm')
        A,M=sheet([((f,d),(2,0,f/8*TAU,d*TAU/8,144,130,36),dict(cz=1.12,ss=2)) for d in range(8) for f in range(8)],8,8,144,130);save(A,'horse');print('horse',time.time()-t,flush=True)
        A,M=sheet([((st,n),(3,st*10+n,0,0,300,250,60),dict(cz=.9,ss=3,sh=.6)) for st in range(7) for n in range(3)],7,3,300,250);save(A,'towns',88);print('towns',time.time()-t,flush=True)
        J=[((k%6,k//6),(4,k,0,0 if k<9 or k==11 else .3,176,176,72),dict(cz=.86,el=.5,ss=3,sh=.35)) for k in range(12)]+[((0,2),(1,0,.6,-1.05,176,176,80),dict(cz=.95,ss=3,sh=.35)),((1,2),(0,0,.9,-.5,176,176,46),dict(cx=.25,cz=1.05,ss=3,sh=.35)),((2,2),(2,0,.8,-.5,176,176,50),dict(cz=1.15,ss=3,sh=.35))]
        A,M=sheet(J,6,3,176,176);save(A,'goods',90)
        # soft clouds and surfaces
        rs=np.random.RandomState(4)
        def fb(n,o=5,b=4,seed=1):
            rs=np.random.RandomState(seed);z=np.zeros((n,n));amp=1
            for i in range(o):
                g=rs.rand(b*2**i,b*2**i);g=np.pad(g,((0,1),(0,1)),mode='wrap');u=np.linspace(0,b*2**i,n,endpoint=False);I=u.astype(int);F=u-I;F=F*F*(3-2*F)
                a=g[np.ix_(I,I)];c=g[np.ix_(I,I+1)];d=g[np.ix_(I+1,I)];e=g[np.ix_(I+1,I+1)];z+=amp*((a*(1-F)+c*F)*(1-F[:,None])+(d*(1-F)+e*F)*F[:,None]);amp*=.5
            return (z-z.min())/(z.max()-z.min())
        n=320;y,x=np.mgrid[0:n,0:n]/(n-1)*2-1;r=np.hypot(x,y);z=fb(n,5,3,9);al=np.clip((z*1.5-.28)-(r**2.2)*1.05,0,1)**.8
        C=np.zeros((n,n,4),np.uint8);C[...,:3]=255;C[...,3]=al*255;Image.fromarray(C,'RGBA').save(OUT+'cloud.webp',quality=50,alpha_quality=70)
        n=256;yy,xx=np.mgrid[0:n,0:n]/n
        w=fb(n,5,2,3);gr=np.sin((yy*11+w*2.6)*TAU)*.5+.5;f=fb(n,3,32,5);v=.55+.28*gr+.25*(f-.5)-.25*(np.abs((yy*4)%1-.5)>.485);W=np.stack([v*92+14,v*54+8,v*30+4],-1);Image.fromarray(np.clip(W,0,255).astype(np.uint8)).save(OUT+'wood.webp',quality=72)
        p=fb(n,6,3,8);q=fb(n,3,40,2);v=.86+.13*p+.06*(q-.5);W=np.stack([v*252,v*232,v*188],-1);Image.fromarray(np.clip(W,0,255).astype(np.uint8)).save(OUT+'paper.webp',quality=72)
        print('all',time.time()-t)
