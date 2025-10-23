import tinytuya
from mss import mss
import numpy as np
from time import sleep
device_id = "d7cb47f62fb7732d02unxg"
device_ip = "192.168.1.50"
device_local_key = "fGx<6K(Q`:4&`VWD"
device_version = "3.5"
d = tinytuya.BulbDevice(
    device_id,
    device_ip,
    device_local_key,
)
d.set_version(3.5)
def get_dominant_color(screenshot, sample=50):
    """Get dominant color from screenshot"""
    img = np.array(screenshot)[:, :, :3]  # Drop alpha
    small = img[::img.shape[0]//sample, ::img.shape[1]//sample]  # Downsample
    avg = small.reshape(-1, 3).mean(axis=0).astype(int)
    return f'#{avg[2]:02x}{avg[1]:02x}{avg[0]:02x}', tuple(map(int, avg[::-1]))
import time
with mss() as sct:
    monitor = sct.monitors[1]  # Main screen
    while True:
        img = sct.grab(monitor)
        hex_color, rgb = get_dominant_color(img)
        red, green, blue = rgb
        print(f'{hex_color} | RGB: {red, green, blue}')
        d.set_colour(red, green, blue)
        sleep(0.1)  # Adjust for your LED update rate
