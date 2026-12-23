from machine import Pin
from time import  sleep

# Mini test blinking LED
led = Pin("LED", Pin.OUT)

# Turn on and off LED
# led.value(1)
# led.value(0)
# led.on()
# led.off()

# 1 way to toggle on and off LED
# while True:
#     led.toggle()
#     sleep(0.5)

# 2 way to toggle on and off LED
while True:
    led.value(1)
    sleep(1)
    led.value(0)
    sleep(1)
