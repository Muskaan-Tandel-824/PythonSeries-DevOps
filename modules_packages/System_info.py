#import modules os, platform, datetime and print current os, current folder and todays.date.

import platform
import os
from datetime import date 

print("Current folder" ,os.getcwd())
print("current os ",platform.system())
print("todays date ",date.today())