# PLC Control Software

## Overview
This project is a PLC (Programmable Logic Controller) control software designed to facilitate communication and management of PLC systems. It supports various communication protocols, including Modbus and Ethernet/IP, and provides a structured approach to handle input and output operations.

## Features
- **PLC Control Management**: Centralized management of PLC operations.
- **Protocol Support**: Implements Modbus and Ethernet/IP protocols for communication.
- **I/O Management**: Efficient handling of input and output operations.
- **Utility Functions**: Includes helper functions for logging and data formatting.
- **Testing**: Comprehensive unit tests to ensure functionality.

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd plc-control-software
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
To run the PLC control software, execute the following command:
```
python src/main.py
```

## Directory Structure
```
plc-control-software
├── src                  # Source code for the application
│   ├── main.py         # Entry point of the application
│   ├── plc_control.py   # Main PLC control class
│   ├── controllers      # Contains PLC controller classes
│   ├── protocols        # Implements communication protocols
│   ├── io              # Manages I/O operations
│   ├── utils           # Utility functions
│   └── types           # Custom types and data structures
├── tests                # Unit tests for the application
├── docs                 # Documentation files
├── scripts              # Deployment scripts
├── .gitignore           # Files to ignore in version control
├── pyproject.toml       # Project configuration
└── requirements.txt     # Required Python packages
```

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.

## License
This project is licensed under the MIT License. See the LICENSE file for details.