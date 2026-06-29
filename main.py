try:
    import urequests as requests
    import utime as time
    from machine import Pin, ADC
    import network
except ImportError:
    import requests
    import time
    class Pin:
        def __init__(self, *a, **kw) : pass
        def value(self, v=None) : return 0
    class ADC:
        def __init__(self, *a) : pass
        def read(self) : return 2048
    class network:
        STA_IF = None
        @staticmethod
        def WLAN(i): return type('WLAN', (), {
            'active': lambda self, x: None,
            'connect': lambda self, s, p: None,
            'isconnected': lambda self: True
        })()
        
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect('my_ssid', 'my_password')
while not wlan.isconnected():
    pass
current_hour = 16 #hardcoded for initial testing
carrot_valve = Pin(1, Pin.OUT)
onion_valve = Pin(2, Pin.OUT)
garlic_valve = Pin(3, Pin.OUT)
green_onion_valve = Pin(4, Pin.OUT)
radish_valve = Pin(5, Pin.OUT)
corn_valve = Pin(6, Pin.OUT)
tomato_valve = Pin(7, Pin.OUT)
zucchini_valve = Pin(8, Pin.OUT)
cucumber_valve = Pin(9, Pin.OUT)
bell_pepper_valve = Pin(10, Pin.OUT)
jalapeno_valve = Pin(11, Pin.OUT)
watermelon_valve = Pin(12, Pin.OUT)
cantaloupe_valve = Pin(13, Pin.OUT)
eggplant_valve = Pin(14, Pin.OUT)
beet_valve = Pin(15, Pin.OUT)
rows = [
    {"name": "carrots", "sensor": 0, "valve": carrot_valve, "threshold": 1500},
    {"name": "onions", "sensor": 1, "valve": onion_valve, "threshold": 1500},
    {"name": "garlic", "sensor": 2, "valve": garlic_valve, "threshold": 1500},
    {"name": "green onions", "sensor": 3, "valve": green_onion_valve, "threshold": 1500},
    {"name": "radishes", "sensor": 4, "valve": radish_valve, "threshold": 1500},
    {"name": "corn", "sensor": 5, "valve": corn_valve, "threshold": 1500},
    {"name": "tomatoes", "sensor": 6, "valve": tomato_valve, "threshold": 1500},
    {"name": "zucchini", "sensor": 7, "valve": zucchini_valve, "threshold": 1500},
    {"name": "cucumbers", "sensor": 8, "valve": cucumber_valve, "threshold": 1500},
    {"name": "bell peppers", "sensor": 9, "valve": bell_pepper_valve, "threshold": 1500},
    {"name": "jalapenos", "sensor": 10, "valve": jalapeno_valve, "threshold": 1500},
    {"name": "watermelon", "sensor": 11, "valve": watermelon_valve, "threshold": 1500},
    {"name": "cantaloupe", "sensor": 12, "valve": cantaloupe_valve, "threshold": 1500},
    {"name": "eggplant", "sensor": 13, "valve": eggplant_valve, "threshold": 1500},
    {"name": "beets", "sensor": 14, "valve": beet_valve, "threshold": 1500},
]
s0 = Pin(16, Pin.OUT)
s1 = Pin(17, Pin.OUT)
s2 = Pin(18, Pin.OUT)
s3 = Pin(19, Pin.OUT)
en1 = Pin(33, Pin.OUT)
en2 = Pin(35, Pin.OUT)
sensor = ADC(Pin(34))
sensor.atten(ADC.ATTN_11DB)
def select_channel(channel):
    s0.value((channel >> 0) & 1)
    s1.value((channel >> 1) & 1)
    s2.value((channel >> 2) & 1)
    s3.value((channel >> 3) & 1)
def read_sensor(sensor_index):
    if sensor_index < 16:
        en1.value(0)
        en2.value(1)
        select_channel(sensor_index)
    else:
        en1.value(1)
        en2.value(0)
        select_channel(sensor_index - 16)
    return sensor.read()
response = requests.get('https://api.open-meteo.com/v1/forecast?latitude=36.3126&longitude=-95.6161&hourly=shortwave_radiation_instant&forecast_days=1')
data = response.json()
if data["hourly"]["shortwave_radiation_instant"][time] <= 800:
    for crop in rows:
        moisture = read_sensor(crop["sensor"])
        print(f"Row {crop["name"]}: {moisture}")
        if moisture > crop["threshold"]:
            crop["valve"].value(1)
            while read_sensor(crop["sensor"]) > crop["threshold"]:
                time.sleep(120)
            crop["valve"].value(0)
        else:
            continue
