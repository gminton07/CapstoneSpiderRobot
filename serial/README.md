# Serial
Backup files for running servo2040 board.

Uses USB CDC communications through the serial library. 

## Files
- __usb_testing.py__ is the Host python script. This should be configured to work on both Linux and Windows machines. 
  - If you cannot run the script as $USER on Linux, you must add yourself to the dialout group which owns the connection:
  ```sudo usermod -aG dialout $USER```.
  Check if this worked with ```groups $USER```.
  Afterwards, it $\color{#f00}{\textsf{SHOULD NOT}}$ require ```sudo``` to run the python script.
  This may require a logout/ restart to fully activate.

## Other notes
- __MicroPython dir__: Holds a copy of the MicroPython files loaded onto the servo2040 board. Current as of 27 Apr 2026.
  - main.py 
    - Uses commands sent by spider_capstone_hardware/SpiderHardwareInterface. Supports colored LED output for some lifecycle states and white LED power indicators.
  - LED_RAINBOW_code.py 
    - Has updated led control methods
