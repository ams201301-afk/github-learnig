import serial
import sys

def read_serial_port(port='COM3', baudrate=9600, timeout=1):
    """Read data from serial port and print to monitor"""
    try:
        # Open serial port
        ser = serial.Serial(port, baudrate, timeout=timeout)
        print(f"Connected to {port} at {baudrate} baud")
        
        # Read and print data
        while True:
            if ser.in_waiting > 0:
                data = ser.readline().decode('utf-8').strip()
                print(data)
    
    except serial.SerialException as e:
        print(f"Error: {e}")
    except KeyboardInterrupt:
        print("\nClosing serial port...")
    finally:
        if ser.is_open:
            ser.close()
            print("Serial port closed")

if __name__ == "__main__":
    # Change 'COM3' to your serial port and baudrate as needed
    read_serial_port(port='COM3', baudrate=9600)
