#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 20 23:59:54 2026

@author: troy
"""

import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0, 2, 0.01)
y = 1 + np.sin(2 * np.pi * x)
plt.plot(x, y)

# Add more plots
plt.plot(x, x)
plt.title('My first plot')

# We now have three plots in memory!
plt.figure(1); plt.plot(x, y)
plt.title('My Second Plot!')
plt.xlabel('x')
plt.ylabel('y')

plt.figure(2); plt.plot(x,x)
plt.xlabel('Time')
plt.ylabel('Temperature')

# Rename y-axis
plt.figure(1)
plt.ylabel('Interest')

plt.figure(3); z = np.random.normal(size=1000)
plt.hist(z, 100) # Plot random samples over 100 spatial points (using 
# histogram)


