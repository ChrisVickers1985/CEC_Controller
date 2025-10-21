import cec
import time

# Initialize libCEC
cec_config = cec.libcec_configuration()
cec_config.strDeviceName = "PythonCEC"
cec_config.bActivateSource = 0
cec_config.deviceTypes.Add(cec.CEC_DEVICE_TYPE_RECORDING_DEVICE)

# Initialize CEC adapter
adapter = cec.ICECAdapter.Create(cec_config)

# Detect adapters
adapters = adapter.DetectAdapters()
if not adapters:
    print("No CEC adapters found")
    exit(1)

# Open the first adapter
if not adapter.Open(adapters[0].strComName):
    print("Failed to open a connection to the CEC adapter")
    exit(1)

print("CEC adapter opened successfully.")

# Callback function for incoming CEC commands
def keypress_callback(key, duration):
    print(f"Key pressed: {key}, duration: {duration}")

# Register the callback
adapter.SetKeyPressCallback(keypress_callback)

print("Listening for HDMI-CEC inputs... Press Ctrl+C to exit.")

try:
    while True:
        # Poll for CEC events
        adapter.Process()
        time.sleep(0.1)
except KeyboardInterrupt:
    print("Exiting...")
finally:
    adapter.Close()
