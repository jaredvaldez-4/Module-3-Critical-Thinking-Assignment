# -*- coding: utf-8 -*-
"""
Created on Sun Jan  4 22:49:57 2026

@author: jared
"""

CURRENTTIME_NOW = int(input("Enter the current time (0-23): "))

hours_to_wait = int(input("Enter the number of hours to wait for the alarm: "))

ALARM_TM = (CURRENTTIME_NOW + hours_to_wait) % 24

# Display the result
print(f"The alarm will go off at {ALARM_TM}:00 on a 24-hour clock.")