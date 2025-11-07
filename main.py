#!/usr/local/bin/python3
# -*- coding: utf-8 -*-

import MAX6675 as MAX6675
import time
from datetime import datetime
import timeit
import Adafruit_DHT


#from prettytable import PrettyTable

#import RPi.GPIO as GPIO

Pin_1 = 4 
Pin_2 = 27
Pin_3 = 13
Pin_4 = 23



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

thermocouple1 = MAX6675.MAX6675(CLK_1, CS_1, DO1, units)
thermocouple2 = MAX6675.MAX6675(CLK_2, CS_2, DO2, units)
thermocouple3 = MAX6675.MAX6675(CLK_3, CS_3, DO3, units)

time.sleep(1)
running = True
start_time = datetime.now()


while(running):
    try:
        
        humidity_3, temperature_3 = Adafruit_DHT.read_retry(Adafruit_DHT.AM2302, Pin_3)

        if humidity_3 is not None and temperature_3 is not None:
             print('Temp = {0:0.1f}*  Humidity = {1:0.1f}% '.format(temperature_3, humidity_3))
        else:
             print('Failed to get reading from 1. Try again!')


        temp1 = thermocouple1.get_temp()
#        print('sensor1 ' ,temp1)
        temp2 = thermocouple2.get_temp()
#        print('sensor2 ' ,temp2)
        temp3 = thermocouple3.get_temp()

        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        run_time = datetime.now() - start_time
        print('date:', current_time, ', run time:', '{}'.format(run_time),  ', sensor1: ', temp1, ', sensor2: ',  temp2,  ', sensor3: ', temp3,  ', temp diff: ', abs(temp1 -temp2))
#        t_rec.append(current_time)
#        t_rec.append('{}'.format(run_time)B)
#        t_rec.append(temp1)
#        t_rec.append(temp2)
#        t_rec.append(abs(temp1 -temp2))

 #       if temp1 < 30:
 #       print("Heat ON")
 #       GPIO.output(H_PIN1,GPIO.HIGH)
 #       else:
 #       time.sleep(5)
 #       print("Heat OFF")
 #       GPIO.output(H_PIN1,GPIO.LOW)


#        tbl.add_row(t_rec)
#        print(tbl.get_html_string())

#        t_data.append(t_rec)
#        print(t_data)
#        html_data = simpletable.fit_data_to_columns(t_data, 5)
#        table = simpletable.SimpleTable(html_data)
#        html_page = simpletable.HTMLPage(table)
#        html_page.save("test_page.html")

        time.sleep(5)

    except KeyboardInterrupt:
        running = False

