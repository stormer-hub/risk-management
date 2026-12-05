#!/usr/bin/env python3
"""Tiens le Cap - simulations de calibrage (Monte-Carlo, numpy). Reproduit la logique de risque de l'outil (v42).
Usage : python3 tlc_sim.py          -> rejoue les tableaux de reference
Hypotheses : trades independants, 3 trades/jour, retrait chaque soir, ni frais ni commissions, pas de plafond de gain du jour.
Gain = R x `gain` sur un gagnant, perte = 1 R sur un perdant. Montants BRUTS (avant partage trader)."""
import numpy as np
def funded(D=500,M=1000,rm=50,mx=10,g=.10,gb=.10,ws=.5,wm=250,wc=0,trail=False,L=100,dl=0,
           p=.5,gain=1.8,q=0,pinc=.146,tpd=3,days=120,N=20000,seed=5):
    """Compte financé. static (trail=False) : drawdown restant = D + gain cumule. trail=True : EOD suiveur verrouille a +L."""
    RMAX=mx*rm; K=max(M,RMAX/g-D); rng=np.random.default_rng(seed)
    tot=np.zeros(N); F=np.full(N,-float(D)); wd=np.zeros(N); first=np.full(N,np.nan); built=np.zeros(N,bool); dead=np.zeros(N,bool); npay=np.zeros(N)
    for day in range(1,days+1):
        dg=np.zeros(N); lastR=np.zeros(N); lastL=np.zeros(N,bool); stop=dead.copy()
        for t in range(tpd):
            C=tot-F; gg=np.where(built|(C>=D+M),g,gb)
            R=np.floor(np.maximum(rm,gg*C)/5+.5)*5; cap=.2*C; over=R>cap; tiny=over&(cap<rm); R=np.where(over,cap,R)
            R=np.where(lastL&(lastR>0),np.maximum(rm,np.minimum(R,lastR)),R); R=np.minimum(R,RMAX)
            over=R>cap; tiny=np.where(over,cap<rm,tiny); R=np.where(over,cap,R)
            R=np.where(tiny,np.maximum(5,np.floor(R/5)*5),np.maximum(1,np.floor(R/5+.5)*5))
            if dl>0:
                room=dl+np.minimum(0,dg); stop|=(room<5); R=np.where(R>room,np.maximum(1,np.floor(room/5)*5),R)
            R=np.minimum(R,np.maximum(1,np.floor(C))); act=~stop&~dead
            inc=rng.random(N)<q; win=rng.random(N)<np.where(inc,pinc,p)
            pnl=np.where(win,R*gain,-R)*act; tot+=pnl; dg+=pnl; lastR=np.where(act,R,lastR); lastL=np.where(act,~win,lastL)
            dead|=act&((tot-F)<=0)
        alive=~dead
        if trail: F=np.where(alive,np.minimum(np.maximum(F,tot-D),L),F)
        C=tot-F; built|=alive&(C>=D+M)
        ex=C-(D+M); top=np.maximum(0,C-(D+K)); w=top+ws*np.maximum(0,dg-top) if ws<1 else ex
        w=np.floor(np.minimum(w,ex))
        if wc>0: w=np.minimum(w,wc)
        w=np.where((ex>0)&alive&(w>=wm),w,0); tot-=w; wd+=w; npay+=(w>0); first=np.where(np.isnan(first)&(w>0),day,first)
    ok=~np.isnan(first)
    return dict(retraits=wd.mean(),p10=np.percentile(wd,10),premier=np.nanmedian(first) if ok.any() else np.nan,
                p75=np.nanpercentile(first,75) if ok.any() else np.nan,ruine=dead.mean())
def evaluation_signature(p=.5,gain=1.8,q=0,pinc=.146,rs=1.8,D=500,T=1000,rm=50,r0=.2,r1=.2,tpd=3,days=60,N=20000,seed=3):
    """Evaluation Signature (drawdown statique, sans consistance)."""
    rng=np.random.default_rng(seed); tot=np.zeros(N); dead=np.zeros(N,bool); done=np.zeros(N,bool); dday=np.full(N,np.nan)
    for day in range(1,days+1):
        lastR=np.zeros(N); lastL=np.zeros(N,bool)
        for t in range(tpd):
            act=~dead&~done; C=D+tot; R0=r0*D
            R=np.where(tot>0,np.maximum(R0,r1*C),np.minimum(R0,np.maximum(rm,r0*C))); R=np.floor(R/5+.5)*5
            rest=T-tot; R=np.where(rest/rs<R,np.maximum(rm,rest/rs),R)
            R=np.where(lastL&(lastR>0),np.maximum(rm,np.minimum(R,lastR)),R)
            cap=.2*C; over=R>cap; tiny=over&(cap<rm); R=np.where(over,cap,R)
            R=np.where(tiny,np.maximum(5,np.floor(R/5)*5),np.maximum(1,np.floor(R/5+.5)*5)); R=np.minimum(R,np.maximum(1,np.floor(C)))
            inc=rng.random(N)<q; win=rng.random(N)<np.where(inc,pinc,p)
            pnl=np.where(win,R*gain,-R)*act; tot+=pnl; lastR=np.where(act,R,lastR); lastL=np.where(act,~win,lastL)
            nd=act&(D+tot<=0); dead|=nd; npass=act&~nd&(tot>=T); dday=np.where(npass&np.isnan(dday),day,dday); done|=npass
    return dict(validee=done.mean(),jours=np.nanmedian(dday) if done.any() else np.nan,j90=np.nanpercentile(dday,90) if done.any() else np.nan,ruine=dead.mean())
ECHELLE=[("Système brut",.95,3.1),("Dégradé léger",.80,2.5),("Dégradé moyen",.70,2.2),("Dégradé fort",.60,2.0),("Plancher de l'outil",.50,1.8),("Stress",.45,1.8)]
# comptes (reglages par defaut de l'outil)
SIG=dict(D=500,M=1000,rm=50,mx=10,ws=.5,wm=250)
R25=dict(D=1000,M=500,rm=50,mx=20,ws=.5,wm=500,wc=5000,trail=True)
R50=dict(D=2000,M=1000,rm=100,mx=30,ws=.5,wm=500,wc=10000,trail=True)
if __name__=='__main__':
    print("Controle Signature financé 50 %/1,8 R (attendu ~41 800 $, jour 15):",funded(**SIG))
    print("Controle évaluation Signature 50 %/1,8 R (attendu 99 %, jour 6):",evaluation_signature())
