from machine import Pin
from time import  sleep

# Pins
red = Pin(15, Pin.OUT)

#Config
UNIT = 0.3

# Mini test blinking LED
led = Pin("LED", Pin.OUT)
led.off()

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
# while True:
#     led.value(1)
#     sleep(1)
#     led.value(0)
#     sleep(1)


# Method for red diode

# Method 1
# red.value(1)
# sleep(1)
# red.value(0)
# sleep(1)

# Method 2
# while True:
#     red.value(1)
#     sleep(1)
#     red.value(0)
#     sleep(2)

# Method S.O.S
def dot():
    red.value(1)
    sleep(UNIT)
    red.value(0)
    sleep(UNIT)

def dash():
    red.value(1)
    sleep(UNIT * 3)
    red.value(0)
    sleep(UNIT)

def latter_gap():
    sleep(UNIT * 2)

def word_gap():
    sleep(UNIT * 5)

while True:
    #S
    dot();  dot(); dot()
    latter_gap()
    #O
    dash(); dash(); dash()
    latter_gap()
    #S
    dot(); dot(); dot()
    word_gap()