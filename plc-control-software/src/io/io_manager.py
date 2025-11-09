class IOManager:
    def __init__(self):
        # Initialize the I/O manager
        self.inputs = {}
        self.outputs = {}

    def read_input(self, device_id):
        # Read input from the specified device
        if device_id in self.inputs:
            return self.inputs[device_id]
        else:
            raise ValueError(f"Input device {device_id} not found.")

    def write_output(self, device_id, value):
        # Write output to the specified device
        if device_id in self.outputs:
            self.outputs[device_id] = value
        else:
            raise ValueError(f"Output device {device_id} not found.")

    def add_input_device(self, device_id, initial_value=None):
        # Add a new input device
        self.inputs[device_id] = initial_value

    def add_output_device(self, device_id, initial_value=None):
        # Add a new output device
        self.outputs[device_id] = initial_value

    def update_input(self, device_id, value):
        # Update the value of an existing input device
        if device_id in self.inputs:
            self.inputs[device_id] = value
        else:
            raise ValueError(f"Input device {device_id} not found.")

    def get_all_inputs(self):
        # Return a dictionary of all input devices and their values
        return self.inputs

    def get_all_outputs(self):
        # Return a dictionary of all output devices and their values
        return self.outputs