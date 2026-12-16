
devices = {
    "Device1": 10,
    "Device2": 150,
    "Device3": 20,
    "Device4": 200
}

threshold = 100

for device, connections in devices.items():

    print(device, "Connections:", connections)

    if connections > threshold:
        print("Warning: Suspicious network activity")
    else:
        print("Normal activity")

