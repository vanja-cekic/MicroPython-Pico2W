from machine import Pin
from time import  sleep

# Mini test blinking LED
led = Pin("LED", Pin.OUT)

while True:
    led.toggle()
    sleep(0.5)