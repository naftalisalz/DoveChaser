from DoveDriver import DoveDriver

from machine import Pin
import time

button_pin = 12

device = DoveDriver( )

# Configure Pin 14 as input with an internal pull-up resistor
button = Pin(button_pin, Pin.IN, Pin.PULL_UP)


while True:
    # Polling: continuously read the pin value
    if button.value() == 0:  # 0 means pressed in a pull-up setup
        device.run()      # Perform action
          
        
    time.sleep(0.01)         # Small 10ms delay to free up CPU



