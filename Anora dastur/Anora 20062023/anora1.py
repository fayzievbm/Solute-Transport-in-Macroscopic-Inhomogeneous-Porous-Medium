# -*- coding: utf-8 -*-
"""
Created on Tue Jun 20 22:35:39 2023

@author: Defender
"""
from matplotlib.font_manager import FontProperties
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import cm
u = np.zeros((40, 50), dtype=float)
v = np.zeros((30, 40), dtype=float)
ro1 = np.zeros((20, 40), dtype=float)
ro2 = np.zeros((40, 20), dtype=float)

def sirt(x,y,u):
    X1, Y1 = np.meshgrid(x, y)
    fig1 = plt.figure(figsize=(6, 6))

    ax1 =fig1.add_subplot(1, 1, 1, projection='3d')
    #surf = ax1.plot_surface(X1, Y1, u,cmap=cm.coolwarm,
     #                  linewidth=0, antialiased=False)
    surf = ax1.plot_wireframe(X1, Y1, u)
    #surf = ax1.plot_wireframe(X1, Y1, u)
    # make the panes transparent
    ax1.xaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    ax1.yaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    ax1.zaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    # make the grid lines transparent
    ax1.xaxis._axinfo["grid"]['color'] = (1, 1, 1, 0)
    ax1.yaxis._axinfo["grid"]['color'] = (1, 1, 1, 0)
    ax1.zaxis._axinfo["grid"]['color'] = (1, 1, 1, 0)
    #ax1.view_init(4,-148)
    #ax1.view_init(6, -152)
    ax1.view_init(40, 40)
    ticksy = np.arange(0, 2, 0.5)
    ticksx = np.arange(-1, 2, 1)
    #ax1.set_xlabel('y')
    #ax1.set_ylabel('x')
    #ax1.set_zlabel('c')
    #text3=ax1.text(1.2,-0.2, ax1.get_zlim3d()[1]*1.1, '$c/c_0$', fontsize=12, fontstyle='italic')
    #text2=ax1.text(-0.488, 1.66, 0.0, 'x', fontsize=12, fontstyle='italic')

    #text1 = ax1.text(1.4634, 1.4, 0.0251, 'y')
    font = FontProperties()
    font.set_family('serif')
    font.set_name('Times New Roman')
    font.set_size(16)
    font.set_style('italic')
    #text1.set_font_properties(font)
    #text2.set_font_properties(font)
    #text3.set_font_properties(font)
    ax1.set_xticks(ticksx)
    ax1.set_yticks(ticksy)
    
    #ax1.yticks(0.01*np.arange(0, 8, 1))
    fig1.savefig('38a.png',dpi=600)

#''' 
u=np.genfromtxt('dvu38a.txt')
#print(u)
N1 = 40
N2 = 30

h1 = 1 / N1
h2 = 1 / N2

x = np.zeros(N1, dtype=float)
y = np.zeros(N2, dtype=float)
for i in range(N1):
    x[i] = (i-20)* h1*2
for j in range(N2):
    y[j] = j * h2*1.5

for i in range(N2):
    for j in range(N1):
        v[i,j]=u[j,i]/0.1

sirt(x,y,v)
''' 


def sirt2(x,y,u):
    X1, Y1 = np.meshgrid(x, y)
    fig1 = plt.figure(figsize=(6, 6))

    ax1 =fig1.add_subplot(1, 1, 1, projection='3d')
    #surf = ax1.plot_surface(X1, Y1, u,cmap=cm.coolwarm,
     #                  linewidth=0, antialiased=False)
    surf = ax1.plot_wireframe(X1, Y1, u)
    #surf = ax1.plot_wireframe(X1, Y1, u)
    # make the panes transparent
    ax1.xaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    ax1.yaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    ax1.zaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    # make the grid lines transparent
    ax1.xaxis._axinfo["grid"]['color'] = (1, 1, 1, 0)
    ax1.yaxis._axinfo["grid"]['color'] = (1, 1, 1, 0)
    ax1.zaxis._axinfo["grid"]['color'] = (1, 1, 1, 0)
    #ax1.view_init(4,-148)
    #ax1.view_init(6, -152)
    ax1.view_init(40, 40)
    ticksy = np.arange(0, 2, 0.5)
    ticksx = np.arange(0, 2.5, 1.0)
    #ticksz = np.arange(0, 0.05, 0.01)
    #ax1.set_xlabel('y')
    #ax1.set_ylabel('x')
    #ax1.set_zlabel('c')
    #text3=ax1.text(1.2,-0.2, ax1.get_zlim3d()[1]*1.1, '$c/c_0$', fontsize=12, fontstyle='italic')
    #text2=ax1.text(-0.488, 1.66, 0.0, 'x', fontsize=12, fontstyle='italic')

    #text1 = ax1.text(1.4634, 1.4, 0.0251, 'y')
    font = FontProperties()
    font.set_family('serif')
    font.set_name('Times New Roman')
    font.set_size(16)
    font.set_style('italic')
    #text1.set_font_properties(font)
    #text2.set_font_properties(font)
    #text3.set_font_properties(font)
    ax1.set_xticks(ticksx)
    ax1.set_yticks(ticksy)
    #ax1.set_zticks(ticksz)
    
    #ax1.yticks(0.01*np.arange(0, 8, 1))
    fig1.savefig('39b.png',dpi=600)
    
ro1=np.genfromtxt('dvu39b.txt')
N1 = 20
N2 = 40
print(np.size(ro1))
h1 = 1 / N1
h2 = 1 / N2

x = np.zeros(N1, dtype=float)
y = np.zeros(N2, dtype=float)
for i in range(N1):
    x[i] = (i)* h1*2
for j in range(N2):
    y[j] = j * h2*1.5

for i in range(N2):
    for j in range(N1):
        ro2[i,j]=0.25-ro1[j,i]

sirt2(x,y,ro2)
'''