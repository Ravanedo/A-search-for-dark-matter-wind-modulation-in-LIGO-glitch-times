"""
This module converts GPS time to Julian Date (JD).
"""


from astropy.time import Time


def GPS_JD(t_GPS):

    time_jdd = Time(t_GPS, format='gps')
    time_jd  = time_jdd.jd
    
    return time_jd 
