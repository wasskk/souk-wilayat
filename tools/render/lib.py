import ctypes,numpy as np,math
L=ctypes.CDLL(str(__import__('pathlib').Path(__file__).with_name('render.so')));f=ctypes.c_float;L.render.argtypes=[ctypes.c_int,ctypes.c_int,f,f,f,f,f,f,ctypes.c_int,ctypes.c_int,ctypes.c_int,f,ctypes.c_void_p,ctypes.c_void_p]
def R(sc,a,ph,yaw,w,h,scale,cx=0,cz=.9,el=.62,ss=3,sh=.55):
    o=np.zeros((h,w,4),np.uint8);m=np.zeros((h,w),np.uint8);L.render(sc,a,ph,yaw,el,cx,cz,scale,w,h,ss,sh,o.ctypes.data,m.ctypes.data);return o,m
