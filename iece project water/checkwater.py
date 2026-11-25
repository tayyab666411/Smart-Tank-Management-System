# # from machine import ADC, Pin
# # import time

# # # Setup HW-038 Water Sensor on GP27 (Powered by 3V3)
# # water_sensor = ADC(Pin(27))

# # # Setup Buzzer Transistor on GP15 (with 1k resistor)
# # buzzer = Pin(15, Pin.OUT)

# # # Adjust this threshold after checking your dry vs. wet console readings
# # THRESHOLD = 29000

# # while True:
# #     # Read analog value (0 = completely dry, up to 65535 = submerged)
# #     water_level = water_sensor.read_u16()
# #     print("Water Level:", water_level)
    
# #     if water_level > THRESHOLD:
# #         buzzer.value(1)  # Beep ON when dipped in water
# #     else:
# #         buzzer.value(0)  # Beep OFF when taken out
        
# #     time.sleep(0.1)





from machine import Pin
import time

enb = Pin(4, Pin.OUT)
in4 = Pin(3, Pin.OUT)
in3 = Pin(2, Pin.OUT)

enb.value(1)  # Enable Motor B
in3.value(1)  # Spin direction
in4.value(0)

while True:
    time.sleep(1)

# from machine import Pin, PWM
# import time

# # Pin Definitions based on your wiring
# enb = PWM(Pin(2))   # GP2 connected to ENB (Speed Control)
# in4 = Pin(3, Pin.OUT)  # GP3 connected to IN4
# in3 = Pin(4, Pin.OUT)  # GP4 connected to IN3

# # Configure PWM frequency for smooth motor operation
# enb.freq(1000)

# # Set motor direction (swap 1 and 0 if it spins backward)
# in4.value(1)
# in3.value(0)

# # Run motor continuously at 100% speed (max 16-bit duty cycle is 65535)
# enb.duty_u16(65535)

# while True:
#     # Keeps the script active so the PWM signal continues running
#     time.sleep(1)

