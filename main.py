from pymavlink import mavutil
import time

PORT = "COM34"   # Change to your Pixhawk port (e.g. COM3 on Windows)
BAUD = 57600            # Try 115200 if needed

# Connect to Pixhawk
master = mavutil.mavlink_connection(PORT, baud=BAUD, source_system=1, source_component=43)

print("Waiting for heartbeat...")
master.wait_heartbeat()
print(f"Connected to system {master.target_system}, component {master.target_component}")

# Send STATUSTEXT every second
try:
    while True:
        master.mav.heartbeat_send(
            mavutil.mavlink.MAV_TYPE_ONBOARD_CONTROLLER, 
            mavutil.mavlink.MAV_AUTOPILOT_INVALID, 0,0,0
        )
        print("sending")
        master.mav.statustext_send(
            mavutil.mavlink.MAV_SEVERITY_ERROR,
            b"Hello World"
        )
        time.sleep(1)

except KeyboardInterrupt:
    print("Stopped")
