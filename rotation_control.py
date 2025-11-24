from zaber_motion.binary import Connection
from zaber_motion import Units
import numpy as np
import time
import datetime

angle_list = np.arange(0, 360, 15)

#open a connection to the device
with Connection.open_serial_port('/dev/ttyUSB0') as connection:
	device_list  = connection.detect_devices()
	print(f"Found {len(device_list)} Device")

	device = device_list[0]
	print(f"Device name: {device.name} \n")

	try:

		
		for i in angle_list:
			#move the turntable
			device.move_absolute(int(i), Units.ANGLE_DEGREES)
			#print the current location and time
			print(datetime.datetime.now())
			print(f"Current postition: {round(device.get_position(unit=Units.ANGLE_DEGREES),1)} deg \n")
			time.sleep(5)

		device.home()
		print(f"Completed! Current postition: {device.get_position(unit=Units.ANGLE_DEGREES)} deg")
		

	except KeyboardInterrupt:
		pass