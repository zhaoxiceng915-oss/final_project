from machine import Pin, ADC, PWM  
from time import sleep           

water_sensor = ADC(Pin(34))       
water_sensor.atten(ADC.ATTN_11DB)  
buzzer = PWM(Pin(25), duty=0)     
threshold = 3000                  

def play_alarm():                 
    """播放一組雙音警報。"""       
    buzzer.freq(880)              
    buzzer.duty(512)              
    sleep(0.2)                   
    buzzer.freq(1320)            
    sleep(0.2)                   
    buzzer.duty(0)               

try:                                         
    while True:                                
        reading = water_sensor.read_u16()     
        if reading >= threshold:                
            print("偵測到積水，警報中：", reading)  
            play_alarm()                        
        else:                                   
            print("乾燥，待機中：", reading)    
        sleep(0.3)                              
finally:                                        
    buzzer.duty(0)                              
    buzzer.deinit()                             

