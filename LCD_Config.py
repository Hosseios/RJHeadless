##
 #  @filename   :   DEV_Config.py
 #  @brief      :   LCD hardware interface implements (GPIO, SPI)
 #  @author     :   Yehui from Waveshare
 #
 #  Copyright (C) Waveshare     July 10 2017
 #
 # Permission is hereby granted, free of charge, to any person obtaining a copy
 # of this software and associated documnetation files (the "Software"), to deal
 # in the Software without restriction, including without limitation the rights
 # to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
 # copies of the Software, and to permit persons to  whom the Software is
 # furished to do so, subject to the following conditions:
 #
 # The above copyright notice and this permission notice shall be included in
 # all copies or substantial portions of the Software.
 #
 # THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
 # IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
 # FITNESS OR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
 # AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
 # LIABILITY WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
 # OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
 # THE SOFTWARE.
 #
 
import os
import time

HEADLESS = str(os.environ.get("RJ_HEADLESS", "0")).lower() in {"1", "true", "yes", "on"}

try:
    if HEADLESS:
        raise ImportError("headless mode")
    import spidev
    import RPi.GPIO as GPIO
except Exception:
    class _DummyGPIO:
        BCM = 0
        OUT = 0
        IN = 0
        PUD_UP = 0
        HIGH = 1
        LOW = 0

        def setmode(self, *_, **__):
            return None

        def setwarnings(self, *_, **__):
            return None

        def setup(self, *_, **__):
            return None

        def output(self, *_, **__):
            return None

    class _DummySPI:
        def writebytes(self, *_):
            return None

        max_speed_hz = 0
        mode = 0

    GPIO = _DummyGPIO()
    spidev = None
    SPI = _DummySPI()
else:
    SPI = spidev.SpiDev(0, 0)

# Pin definition
LCD_RST_PIN         = 27
LCD_DC_PIN          = 25
LCD_CS_PIN          = 8
LCD_BL_PIN          = 24

def epd_digital_write(pin, value):
    try:
        GPIO.output(pin, value)
    except Exception:
        return None

def Driver_Delay_ms(xms):
    time.sleep(xms / 1000.0)

def SPI_Write_Byte(data):
    try:
        SPI.writebytes(data)
    except Exception:
        return None

def GPIO_Init():
    try:
        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)
        GPIO.setup(LCD_RST_PIN, GPIO.OUT)
        GPIO.setup(LCD_DC_PIN, GPIO.OUT)
        GPIO.setup(LCD_CS_PIN, GPIO.OUT)
        GPIO.setup(LCD_BL_PIN, GPIO.OUT)
        if hasattr(SPI, "max_speed_hz"):
            SPI.max_speed_hz = 9000000
        if hasattr(SPI, "mode"):
            SPI.mode = 0b00
    except Exception:
        return -1
    return 0;

### END OF FILE ###