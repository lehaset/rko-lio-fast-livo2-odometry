import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.ticker import MaxNLocator
out=Path('results/comparison'); out.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#1a3444','xtick.color':'#344854','ytick.color':'#344854','figure.dpi':170,'font.family':'DejaVu Sans'})
ref=np.loadtxt('datasets/corridor_tum.txt')
Y=ref[:,1:4];stamp=ref[:,0]-ref[0,0]
curves=[]
for label in ['baseline','no_deskew']:
 est=np.loadtxt(f'results/{label}_0/{label}_tum_0.txt'); j=np.clip(np.searchsorted(est[:,0],ref[:,0]),1,len(est)-1);j=np.where(abs(est[j,0]-ref[:,0])<abs(est[j-1,0]-ref[:,0]),j,j-1)
 X=est[j,1:4];X0=X-X.mean(0);Y0=Y-Y.mean(0)
 U,_,V=np.linalg.svd(Y0.T@X0); D=np.eye(3);D[-1,-1]=np.linalg.det(U@V);R=U@D@V
 A=X0@R.T+Y.mean(0); curves.append((A,np.linalg.norm(A-Y,axis=1)))
fig,ax=plt.subplots(figsize=(8.1,2.6),layout='constrained')
ax.plot(Y[:,0],Y[:,1],c='#333333',lw=2.2,label='Reference',alpha=.7)
ax.plot(curves[0][0][:,0],curves[0][0][:,1],c='#00818b',lw=1.1,label='RKO-LIO / deskew on')
ax.plot(curves[1][0][:,0],curves[1][0][:,1],c='#d27235',lw=.9,ls='--',label='Deskew off')
ax.set_aspect('equal','box');ax.legend(loc='upper center',bbox_to_anchor=(.5,1.48),ncol=3,frameon=False);ax.set_xlabel('x (m)');ax.set_ylabel('y (m)');ax.grid(alpha=.18);fig.savefig(out/'trajectory.png',bbox_inches='tight',dpi=220);plt.close(fig)
fig,ax=plt.subplots(figsize=(8.1,2.65),layout='constrained')
ax.plot(stamp,curves[0][1],lw=.9,c='#00818b',label='Deskew on')
ax.plot(stamp,curves[1][1],lw=.8,c='#d27235',label='Deskew off',alpha=.8)
ax.set_xlabel('Elapsed sensor time (s)');ax.set_ylabel('Absolute position error (m)');ax.set_ylim(bottom=0);ax.grid(alpha=.18);ax.legend(frameon=False,ncols=2,loc='upper left');fig.savefig(out/'ape_time.png',dpi=220);plt.close(fig)
x=np.array([1,2,5,10,20,50,100]);b=[8.3561,4.3567,2.0563,1.3436,1.0765,.8494,.7038];n=[10.0116,5.1019,2.3731,1.6156,1.2994,1.0541,.9100]
fig,ax=plt.subplots(figsize=(7.8,3.0),layout='constrained')
ax.plot(x,b,'o-',c='#00818b',lw=2,label='Deskew on');ax.plot(x,n,'s--',c='#d27235',lw=1.8,label='Deskew off')
ax.set_xscale('log');ax.set_xticks(x,labels=[str(y) for y in x]);ax.set_xlabel('Reference segment length (m)');ax.set_ylabel('Mean translational RPE (%)');ax.set_ylim(bottom=0);ax.grid(alpha=.18);ax.legend(frameon=False);fig.savefig(out/'segment.png',dpi=220);plt.close(fig)
