import pyvisa as visa
import numpy as np
import time

# Resource manager object,
rm = visa.ResourceManager()
print(rm.list_resources()) 

# USB resource class,
mm1 =  rm.open_resource('USB0::0x05E6::0x2100::1270034::INSTR') 
mm1.timeout = None
mm1.write('SAMPL:COUN 1')

# Live acquistion,
while True:
    resistance = float(mm1.query('MEASure:FRESistance?'))
    temperature = (1.3573*(1/10**5))*resistance**2 + 0.2296*resistance + 29.743
    print(f"Temperature (Kelvin): " + str(round(temperature, 1)))
    time.sleep(2)

# Delete all objects,
mm1.clear()
mm1.close()
rm.close()
