"""
This module transforms angular coordinates from the Detector Frame (DF) to the Galactic Wind Frame (GWF).
"""

import numpy as np
from numpy import pi


def change_pictures(cost,phi):

    theta_p = np.arcsin(pow(1-cost**2,0.5)*np.cos(phi))

    if 0 < phi:

       phi_p = np.arccos(cost*pow(1-np.sin(theta_p)**2,-0.5))

    else:
          
       phi_p = 2*pi - np.arccos(cost*pow(1-np.sin(theta_p)**2,-0.5))

    
    return  theta_p, phi_p
