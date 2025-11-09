# This file is the entry point of the application. It initializes the PLC control system and starts the main loop for communication with the PLC.

from plc_control import PLCControl

def main():
    plc_control = PLCControl()
    plc_control.initialize()
    
    try:
        while True:
            plc_control.run()
    except KeyboardInterrupt:
        plc_control.shutdown()

if __name__ == "__main__":
    main()