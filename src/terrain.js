let nImg=0;const IMG=u=>{const i=new Image;i.decoding='async';i.onload=()=>nImg++;i.src='img/'+u;return i},ok=m=>!!m&&m.complete&&m.naturalWidth>0;
const E0=[-900,-650,2800,2300],FE=[-110,-110,1200,1200],seaI=IMG('sea.webp'),l0I=IMG('l0.webp'),foamI=IMG('foam.webp'),L1=[],L2=[["n00.webp", 0.0, -10.0, 200.0, 240.0], ["n01.webp", 200.0, -10.0, 200.0, 240.0], ["n02.webp", 400.0, -10.0, 200.0, 240.0], ["n03.webp", 600.0, -10.0, 200.0, 240.0], ["n04.webp", 800.0, -10.0, 200.0, 240.0], ["h00.webp", 560.0, 600.0, 170.0, 150.0], ["h01.webp", 730.0, 600.0, 170.0, 150.0], ["h10.webp", 560.0, 750.0, 170.0, 150.0], ["h11.webp", 730.0, 750.0, 170.0, 150.0]].map(([s,a,b,w,h])=>({s,e:[a,b,w,h],i:null}));
for(let j=0;j<4;j++)for(let i=0;i<4;i++)L1.push({s:`t${j}${i}.webp`,e:[-110+i*300,-110+j*300,300,300],i:null});
let WV=null,WC=null;{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');let q=7;const r=()=>(q=q*16807%2147483647)/2147483647;g.lineCap='round';for(let k=0;k<64;k++){const X=r()*256,Y=r()*256,L=7+r()*20,a=.06+r()*.14,w=.8+r()*1.3;g.strokeStyle=`rgba(230,247,255,${a})`;g.lineWidth=w;for(const ox of[-256,0,256])for(const oy of[-256,0,256]){g.beginPath();g.moveTo(X+ox-L/2,Y+oy+1);g.quadraticCurveTo(X+ox,Y+oy-2.4,X+ox+L/2,Y+oy+1);g.stroke()}}WV=1;WC=c;createImageBitmap?.(c).then(b=>WC=b).catch(()=>{})}
const TCs=[document.createElement('canvas'),document.createElement('canvas')],TXs=[TCs[0].getContext('2d'),TCs[1].getContext('2d',{alpha:false})];let tk='',fq=60,slowT=0,lite=false,lt0=0;const SC=document.createElement('canvas'),sx2=SC.getContext('2d',{alpha:false});
function terrain(z){
 const on=e=>sx(e[0])<W&&sy(e[1])<H&&sx(e[0]+e[2])>0&&sy(e[1]+e[3])>0,k=z*D,v0=ux(0),v1=uy(0),v2=ux(W),v3=uy(H),inR=(a,b,c,d)=>v0>=a&&v1>=b&&v2<=c&&v3<=d,di=(g,m,e)=>g.drawImage(m,sx(e[0]),sy(e[1]),e[2]*z,e[3]*z*AY);
 const land=inR(0,240,1000,1100);
 // if the phone cannot keep up for 4 seconds, the moving waves are turned off for the rest of the visit
 {const d=T-lt0;lt0=T;if(d>0&&d<.5){fq=fq*.95+.05/d;slowT=fq<36?slowT+d:0;if(slowT>4)lite=true}}
 // the sea is smooth, so it is painted small and stretched: the waves cost little
 const wav=WC&&!lite&&z>.6;
 if(!land&&!wav){x.fillStyle='#0a2440';x.fillRect(0,0,W,H);if(ok(seaI))di(x,seaI,E0)}
 if(!land&&wav){const r=Math.min(1,960/Math.max(W,H)),w=Math.ceil(W*r),h=Math.ceil(H*r);if(SC.width!==w||SC.height!==h){SC.width=w;SC.height=h}
  sx2.setTransform(r,0,0,r,0,0);sx2.fillStyle='#0a2440';sx2.fillRect(0,0,W,H);if(ok(seaI))di(sx2,seaI,E0);
  {const t=calm?0:T,q=46*z*r,ox=r*(W/2-cam.x*z)+((t*1.1*z*r)%q),oy=r*(H/2-cam.y*z)+((t*.35*z*r)%q);sx2.setTransform(1,0,0,1,0,0);sx2.globalAlpha=Math.min(1,(z-.6)*1.5);for(let X=(ox%q)-q;X<w;X+=q)for(let Y=(oy%q)-q;Y<h;Y+=q)sx2.drawImage(WC,X,Y,q,q);sx2.globalAlpha=1}
  x.drawImage(SC,0,0,W,H)}
 // land is drawn once into a screen-size picture and reused while the camera stands still
 const key=[cam.x,cam.y,z,AY,W,H,D,nImg,land].join(),TC=TCs[+land],tx=TXs[+land];
 if(key!==tk){tk=key;if(TC.width!==W*D||TC.height!==H*D){TC.width=W*D;TC.height=H*D}tx.setTransform(1,0,0,1,0,0);tx.clearRect(0,0,TC.width,TC.height);tx.setTransform(D,0,0,D,0,0);tx.imageSmoothingQuality='medium';
  const lay=[[L1,1.3,3,[-110,-110,1090,1090]],[L2,3.2,2]],use=lay.map(([L,lo,sp])=>k<lo?0:Math.min(1,(k-lo)*sp));
  // a layer that covers the whole screen hides the ones under it, so those are skipped
  const full=lay.map(([L,lo,sp,r],j)=>{if(use[j]<1)return false;const t=L.filter(t=>on(t.e));if(!t.length||!t.every(t=>ok(t.i)))return false;if(r)return inR(...r);return t.some(t=>inR(t.e[0],t.e[1],t.e[0]+t.e[2],t.e[1]+t.e[3]))}),top=full[1]?2:full[0]?1:0;
  if(!top&&ok(l0I))di(tx,l0I,E0);
  lay.forEach(([L],j)=>{if(!use[j]||top>j+1)return;tx.globalAlpha=use[j];for(const t of L){if(!on(t.e))continue;t.i??=IMG(t.s);if(ok(t.i))di(tx,t.i,t.e)}tx.globalAlpha=1});
  if(z>1.1&&!land&&ok(foamI)){tx.globalAlpha=.75*Math.min(1,(z-1.1)*2);di(tx,foamI,FE);tx.globalAlpha=1}
  // the countries around are a little darker, so Algeria stands out
  tx.save();tx.setTransform(D*z,0,0,D*z*AY,D*(W/2-cam.x*z),D*(H/2-cam.y*z*AY));tx.globalCompositeOperation='source-atop';tx.fillStyle='rgba(6,12,24,.4)';tx.fill(ALG,'evenodd');
  // mountain paths (dashes) and desert tracks (dots) are drawn here once, not every frame
  if(z>.7){tx.globalCompositeOperation='source-over';tx.lineCap='round';tx.setLineDash([7/z,6/z]);tx.strokeStyle='rgba(58,28,10,.8)';tx.lineWidth=2.6/z;tx.beginPath();for(const[a,b]of EG[2]){tx.moveTo(C[a][0],C[a][1]);tx.lineTo(C[b][0],C[b][1])}tx.stroke();tx.setLineDash([.1,8/z]);tx.strokeStyle='rgba(255,236,190,.95)';tx.lineWidth=3.4/z;tx.beginPath();for(const[a,b]of EG[3]){tx.moveTo(C[a][0],C[a][1]);tx.lineTo(C[b][0],C[b][1])}tx.stroke();tx.setLineDash([])}
  tx.restore()}
 x.drawImage(TC,0,0,W,H)}
