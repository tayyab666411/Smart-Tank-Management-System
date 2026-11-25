# from machine import Pin, time_pulse_us
# import time

# # Pin setup based on your wiring
# trig = Pin(28, Pin.OUT)
# echo = Pin(27, Pin.IN)

# def get_distance():
#     # Ensure trigger is low
#     trig.low()
#     time.sleep_us(2)
    
#     # Send 10us pulse to trigger
#     trig.high()
#     time.sleep_us(10)
#     trig.low()
    
#     # Measure echo pulse duration (timeout set to 30ms)
#     duration = time_pulse_us(echo, 1, 30000)
    
#     # If timeout occurs, duration is negative
#     if duration < 0:
#         return None
        
#     # Calculate distance in cm (Speed of sound ~ 343 m/s -> 0.0343 cm/us)
#     distance = (duration * 0.0343) / 2
#     return distance

# print("Move your hand back and forth in front of the sensor...")

# while True:
#     dist = get_distance()
    
#     if dist is None or dist > 30:
#         print("Range Error (> 30 cm or no echo)")
#     else:
#         print(f"Distance: {dist:.1f} cm")
        
#     time.sleep(0.2)  # Read 5 times per second
# from machine import ADC, Pin
# import time

# # Initialize ADC on GP26
# water_sensor = ADC(Pin(26))

# while True:
#     # Read 16-bit analog value (0 to 65535)
#     raw_value = water_sensor.read_u16()
    
#     # Convert to voltage (0 to 3.3V)
#     voltage = (raw_value / 65535) * 3.3
    
#     print(f"Raw Value: {raw_value} | Voltage: {voltage:.2f}V")
#     time.sleep(0.5)
from machine import ADC, Pin
import time

# Initialize ADC on GP26 (ADC0)
adc = ADC(Pin(26))

# --- CONFIGURATION ---
# Select your ACS712 module sensitivity (in V/A):
# 5A module  = 0.185
# 20A module = 0.100
# 30A module = 0.066
SENSITIVITY = 0.185  

# Voltage divider scaling factor:
# Set to 1.0 if connected directly (not recommended).
# If using 1k (top) and 2k (bottom) resistors: (1000 + 2000) / 2000 = 1.5
DIVIDER_RATIO = 1.5  

VREF = 3.3  # Pico ADC reference voltage

def read_voltage(samples=100):
    """Reads and averages ADC samples to reduce motor PWM/brush noise."""
    total = 0
    for _ in range(samples):
        total += adc.read_u16()
        time.sleep_us(50)
    avg_raw = total / samples
    # Convert 16-bit ADC value to actual sensor output voltage
    pin_voltage = (avg_raw / 65535) * VREF
    return pin_voltage * DIVIDER_RATIO

# Auto-calibrate zero-current offset on startup (keep motor stopped!)
print("Calibrating zero-current offset... Do not run motor.")
time.sleep(1)
zero_offset_voltage = read_voltage(samples=500)
print(f"Calibration complete. Zero-current voltage: {zero_offset_voltage:.3f} V\n")

# Main loop to measure motor current
while True:
    sensor_voltage = read_voltage(samples=200)
    
    # Calculate current in Amperes
    current_amps = (sensor_voltage - zero_offset_voltage) / SENSITIVITY
    
    # Filter out tiny floating noise when motor is idle
    if abs(current_amps) < 0.03:
        current_amps = 0.0

    print(f"Sensor V: {sensor_voltage:.3f} V | Motor Current: {current_amps:.2f} A")
    time.sleep(0.5)

