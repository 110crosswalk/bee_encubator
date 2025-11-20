#!/usr/local/bin/python3
# -*- coding: utf-8 -*-

import MAX6675 as MAX6675
import time
from datetime import datetime, timedelta 
import timeit
import Adafruit_DHT

import RPi.GPIO as GPIO

Pin_1 = 4 
Pin_2 = 27
Pin_3 = 13
Pin_4 = 23


Relay_Ch1 = 20
Relay_Ch2 = 21
Relay_Ch3 = 26


#sensor1
CLK_1 = 22
CS_1 = 16
DO1 = 24

#sensor2
CLK_2 = 12
CS_2 = 5
DO2 = 25

#sensor3
CLK_3 = 18
CS_3 = 17
DO3 = 19

#c = celsius
#f = Fahrenheit
#k = kelvin
units = "c"

Out_Side_Pin_4 = 23


PIN = Pin_2
CLK = CLK_2
CS = CS_2
DO = DO2
Relay_Ch = Relay_Ch2

temp_list=[]

HEAT_ON = GPIO.LOW
HEAT_OFF = GPIO.HIGH

#HEAT_ON = 0
#HEAT_OFF = 1

thermocouple = MAX6675.MAX6675(CLK, CS, DO, units)
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

GPIO.setup(Relay_Ch, GPIO.OUT)


running = True
start_time = datetime.now()
Heat_Run_time = timedelta(0, 0, 0, 0, 0, 0)
Heat_Flag = 1

#Heat_On_time = 0
#Heat_Off_time = 0
#Heat_Run_time = 0
#Heat_Flag = 0

MIN_TEMP_ON = 23.00
MIN_TEMP_OFF = 24.00

temperature = 0.00
Heat_On_time = datetime.now()
Heat_On = 0
Total_Loop = 0


humidity, temperature = Adafruit_DHT.read_retry(Adafruit_DHT.AM2302, PIN)
Out_humidity, Out_temperature = Adafruit_DHT.read_retry(Adafruit_DHT.AM2302, Out_Side_Pin_4)
temp = thermocouple.get_temp()

if temperature < MIN_TEMP_ON:
    Heat_On_time = datetime.now()
    Heat_Flag = 1
    print("Heat ON")
    GPIO.output(Relay_Ch, HEAT_ON)
else:
    print("Heat OFF")
    GPIO.output(Relay_Ch, HEAT_OFF)
    Heat_Flag = 0


while(running):
    try:
        
        humidity, temperature = Adafruit_DHT.read_retry(Adafruit_DHT.AM2302, PIN)
        Out_humidity, Out_temperature = Adafruit_DHT.read_retry(Adafruit_DHT.AM2302, Out_Side_Pin_4)
        temp = thermocouple.get_temp()

        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        run_time = datetime.now() - start_time


        if humidity is not None and temperature is not None and Out_temperature is not None and Out_humidity is not None:
             print('Temp={0:0.1f}*C, Humidity={1:0.1f}%, LTemp={2:0.1f}*C, OTemp={3:0.1f}*C, OHumidity={4:0.1f}%'.format(temperature, humidity, temp, Out_temperature, Out_humidity), end="")
#             print('Out Temp = {0:0.1f}*C  Out Humidity = {1:0.1f}%'.format(Out_temperature, Out_humidity))
        else:
             print('Failed to get reading from 1. Try again!')
             continue

        temp_list.append(temperature)
    
        if len(temp_list) > 17:
             temp_avg5 =  sum(temp_list[:5]) / 5
             temp_avg15 =  sum(temp_list[:13]) / 13 
             del temp_list[0]
             print(', avg5={0:0.2f}*C, avg15={1:0.2f}*C, Num={2:0.5f}'.format(temp_avg5, temp_avg15, temp_avg5/temp_avg15), end="")
#            print(temp_avg5, temp_avg15, temp_avg5/temp_avg15)


#        print(len(temp_list))
     
 
        if temperature < MIN_TEMP_ON and Heat_Flag == 0:
             Heat_On_time = now
             Heat_Flag = 1
             print("Heat ON")
             GPIO.output(Relay_Ch, HEAT_ON)


        if temperature > MIN_TEMP_OFF and Heat_Flag == 1:
             print("Heat OFF")
             Heat_Flag = 0
             GPIO.output(Relay_Ch, HEAT_OFF)

        if Heat_Flag == 1:
             Heat_Run_time =  (now - Heat_On_time) + Heat_Run_time
             Heat_On = Heat_On + 1


        print(', date:', current_time, ', run time:',  str(run_time).split('.', 2)[0],  ', Heat On/Off:', Total_Loop, '/', Heat_On)
        #print('date:', current_time, ', run time:', '{}'.format(run_time),  ', Heat On Time: ',  '{"%H:%M:%S"}'.format(Heat_Run_time))

#        print('--------------', Total_Loop, '/', Heat_On, '-----------')
        time.sleep(5)
        Total_Loop = Total_Loop + 1 


    except KeyboardInterrupt:
        running = False
        GPIO.output(Relay_Ch, HEAT_OFF)
    
    except Exception as e:
        running = False
        GPIO.output(Relay_Ch, HEAT_OFF)
        print(f"Caught custom error: {e}")

#    finally:
#        GPIO.output(Relay_Ch, HEAT_OFF)

