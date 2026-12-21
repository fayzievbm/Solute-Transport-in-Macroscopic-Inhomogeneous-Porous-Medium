# -*- coding: utf-8 -*-
"""
Created on Thu May 23 18:26:55 2019

@author: Komiljon
"""
import numpy as np
#import modulAnora
import matplotlib.pyplot as plt

#to'r parametrlari
N=20#40
M=20 #30
tmax=1500
h1=0.05
h2=0.05
tau=0.5

#model parametrlari
myu=1e-9
k0=1e-2
u=6e-4
c00=0.1
w1=0.1
w2=0.1
D1=5e-5
D2=1e-5
D3=1e-5
epsilon=0.25


#Procedure Nach_Dan;{Boshlang'ich va chegaraviy shartlar}
K1=np.zeros((N+1,M+1,tmax+1), dtype=float)
c=np.zeros((N+1,M+1,tmax+1), dtype=float)
c1=np.zeros((N+1,M+1,tmax+1), dtype=float)
eps=np.zeros((N+1,M+1,tmax+1), dtype=float)
Nab_p=np.zeros((N+1,M+1,tmax+1), dtype=float)
alpha=np.zeros((N+1), dtype=float)
bet=np.zeros((N+1), dtype=float)
s=np.zeros((N+1), dtype=float)
q=np.zeros((N+1), dtype=float)
q0=np.zeros((N+1), dtype=float)
gam=np.zeros((M+1), dtype=float)
delta=np.zeros((M+1), dtype=float)
#K1,c,c0,c1,c10,eps,eps0,Nab_p
c[0,:,:]=c00
eps[:,:,:]=epsilon

#  /// Por ni fisoblash funksiyasi
def Por(i,j,k):
  return eps[i,j,k-1]#+0.5*tau*(w1*(epsilon-eps[i,j,k-1])*abs(Nab_p[i,j,k-1])-w2*eps[i,j,k-1]*c[i,j,k-1]);
#---------
def progonka1(j,k):
    A=0.5*tau*(D1/(h1*h1)+u/h1)
    B=1+(D1*tau)/(h1*h1)+(0.5*tau*u)/h1
    E=(0.5*tau*D1)/(h1*h1)
    alpha[0]=c00
    bet[0]=0
    for i in range(1, N):
        f=D2*(0.5*tau)/(h2*h2)*(c[i,j-1,k-1]-2*c[i,j,k-1]+c[i,j+1,k-1])+(eps[i,j,k]-eps[i,j,k-1])/epsilon+c[i,j,k-1]
        alpha[i]=(f+A*alpha[i-1])/(B-A*bet[i-1])
        bet[i]=E/(B-A*bet[i-1])
      
    c[N,j,k]=alpha[N-1]/(1-bet[N-1]);
    for i in range(N-1,-1,-1):
        c[i,j,k]=alpha[i]+bet[i]*c[i+1,j,k];

def progonka2(i,k,half_step):
    A=0.5*tau*D2/(h2*h2)
    B=1+(D2*tau)/(h2*h2)+(0.5*tau*u)/h1
    E=(0.5*tau*D2)/(h2*h2)
    gam[0]=s[i]
    delta[0]=0
    for j in range(1, M):
        axial_diffusion = D1*(0.5*tau)/(h1*h1)*(
            half_step[i-1,j]-2*half_step[i,j]+half_step[i+1,j]
        )
        axial_advection = 0.5*tau*u/h1*half_step[i-1,j]
        F = (half_step[i,j] + axial_diffusion + axial_advection
             + (eps[i,j,k]-eps[i,j,k-1])/epsilon)
        gam[j]=(F+A*gam[j-1])/(B-A*delta[j-1]);
        delta[j]=E/(B-A*delta[j-1]);
      
    c[i,M,k]=gam[M-1]/(1-delta[M-1]);
    for j in range(M-1,-1,-1):
        c[i,j,k]=gam[j]+delta[j]*c[i,j+1,k];

def progonka4(i,k):
    A=0.5*D3*tau/(h2*h2)
    B=1+0.5*2*D3*tau/(h2*h2)
    E=A
    gam[0]=D2/D3*(c[i,1,k]-c[i,0,k])
    delta[0]=1
    c1[i,0,k]=c[i,0,k]
    for j in range(1, M):
        F=c1[i,j,k-1];
        gam[j]=(F+A*gam[j-1])/(B-A*delta[j-1]);
        delta[j]=E/(B-A*delta[j-1]);
      
    c1[i,M,k]=gam[M-1]/(1-delta[M-1]);
    for j in range(M-1,-1,-1):
        c1[i,j,k]=gam[j]+delta[j]*c1[i,j+1,k];

def progonka3(i,k):
    A=0.5*D3*tau/(h2*h2)
    B=1+0.5*2*D3*tau/(h2*h2)
    E=A
    gam[0]=c00
    delta[0]=0
    for j in range(1, M):
        F=c1[i,j,k-1];
        gam[j]=(F+A*gam[j-1])/(B-A*delta[j-1]);
        delta[j]=E/(B-A*delta[j-1]);
      
    c1[i,M,k]=gam[M-1]/(1-delta[M-1]);
    for j in range(M-1,-1,-1):
        c1[i,j,k]=gam[j]+delta[j]*c1[i,j+1,k]

#Boshlandi
s2=0
k=0

for k in range(1,tmax+1):
    for i in range(N+1):
        for j in range(M+1):
            eps[i,j,k]=Por(i,j,k)
    for j in range(M):
        progonka1(j,k)
    i=0
    progonka3(i,k)
    for i in range(1,N+1):
        progonka4(i,k)   
        
    for j in range(M):    
        for i in range(N+1):
            eps[i,j,k]=Por(i,j,k)
    # Use the intermediate low-mobility trace for the second mobile sweep.
    s[:] = c1[:,0,k]
    half_step = c[:,:,k].copy()
    for i in range(1, N):
        progonka2(i,k,half_step)
    i=0
    progonka3(i,k)
    for i in range(1,N+1):
        progonka4(i,k)   
    
    for j in range(M):    
        for i in range(N+1):
            K1[i,j,k]=(eps[i,j,k]*eps[i,j,k]*eps[i,j,k])/(1-eps[i,j,k])**2;
            Nab_p[i,j,k]=(eps[i,j,k]*u)/(k0*K1[i,j,k]);  

x = np.zeros(N +1, dtype=float)
y = np.zeros(M +1, dtype=float)
for i in range(N+1 ):
    x[i] = i* h1
for j in range(M+1 ):
    y[j] =(j) * h2

c[:,0,:]=c1[:,0,:]

c2 = np.zeros((N+1, 2*(M+1)), dtype=float)
c2[:,:(M+1)]=c1[:,:,1001]
c2[:,(M+1):]=c[:,:,1001]

X1, Y1 = np.meshgrid(x, y)
fig1 = plt.figure(figsize=(6, 6))
ax1 =fig1.add_subplot(1, 1, 1, projection='3d')
surf = ax1.plot_wireframe(X1, Y1, c2[:,0:(2*(M+1)):2]) 
plt.show()       

#x = np.linspace(0, h*(nk-1), num=nk, endpoint=True)

#modulAnora.grafik(x,c,1e3*ca,1e3*cp,tm,tau,nk)



