from pymavlink import mavutil

# Connect to Pixhawk via your serial port (adjust for your setup)
PORT = "COM35"  # Replace with your port (e.g., "/dev/ttyUSB0" on Linux)
BAUD = 57600    # Baud rate (match with Pixhawk configuration)

# Establish MAVLink connection
master = mavutil.mavlink_connection(PORT, baud=BAUD)

print("Waiting for heartbeat...")
master.wait_heartbeat()  # Wait for a heartbeat from Pixhawk to establish the connection
print(f"Connected to system {master.target_system}, component {master.target_component}")

# Wait for STATUS_TEXT messages and print them
try:
    while True:
        msg = master.recv_match(type='STATUSTEXT', blocking=True)  # Wait for STATUS_TEXT messages
        if msg:
            # Print the received STATUS_TEXT message
            print(f"Received STATUS_TEXT: {msg.text}")
            
except KeyboardInterrupt:
    print("Stopped listening for STATUS_TEXT messages.")
