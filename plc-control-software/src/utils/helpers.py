def log_message(message):
    print(f"[LOG] {message}")

def format_data(data):
    return str(data)

def validate_input(input_data, expected_type):
    if not isinstance(input_data, expected_type):
        raise ValueError(f"Expected input of type {expected_type}, got {type(input_data)}")
    
def handle_error(error_message):
    print(f"[ERROR] {error_message}")