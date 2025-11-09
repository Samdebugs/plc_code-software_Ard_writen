from pyEthernetIP import EtherNetIP
from utils.helpers import log_message, handle_error

class EthernetIPProtocol:
    def __init__(self, ip_address, port=44818):
        self.ip_address = ip_address
        self.port = port
        self.connection = None

    def connect(self):
        """Establish a connection to the PLC using Ethernet/IP"""
        try:
            self.connection = EtherNetIP(self.ip_address, self.port)
            self.connection.connect()
            log_message(f"Connected to PLC at {self.ip_address}:{self.port}")
            return True
        except Exception as e:
            handle_error(f"Failed to connect to PLC: {str(e)}")
            return False

    def disconnect(self):
        """Disconnect from the PLC"""
        try:
            if self.connection:
                self.connection.close()
                self.connection = None
                log_message("Disconnected from PLC")
                return True
            return False
        except Exception as e:
            handle_error(f"Error disconnecting from PLC: {str(e)}")
            return False

    def send_data(self, data):
        """Send data to the PLC"""
        if not self.connection:
            raise ConnectionError("Not connected to PLC")
        try:
            self.connection.write(data)
            log_message(f"Data sent to PLC: {data}")
            return True
        except Exception as e:
            handle_error(f"Failed to send data to PLC: {str(e)}")
            return False

    def receive_data(self):
        """Receive data from the PLC"""
        if not self.connection:
            raise ConnectionError("Not connected to PLC")
        try:
            data = self.connection.read()
            log_message(f"Data received from PLC: {data}")
            return data
        except Exception as e:
            handle_error(f"Failed to receive data from PLC: {str(e)}")
            return None

    def read_tag(self, tag_name):
        """Read a tag value from the PLC"""
        if not self.connection:
            raise ConnectionError("Not connected to PLC")
        try:
            value = self.connection.read_tag(tag_name)
            log_message(f"Read tag {tag_name}: {value}")
            return value
        except Exception as e:
            handle_error(f"Failed to read tag {tag_name}: {str(e)}")
            return None

    def write_tag(self, tag_name, value):
        """Write a tag value to the PLC"""
        if not self.connection:
            raise ConnectionError("Not connected to PLC")
        try:
            self.connection.write_tag(tag_name, value)
            log_message(f"Wrote value {value} to tag {tag_name}")
            return True
        except Exception as e:
            handle_error(f"Failed to write to tag {tag_name}: {str(e)}")
            return False