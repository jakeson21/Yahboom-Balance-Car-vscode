import asyncio
from bleak import BleakScanner, BleakClient

# YahBoom_BL, Address: 2B:B2:02:04:FD:E2

# Replace with your actual device's Bluetooth 5 / BLE MAC address
DEVICE_MAC_ADDRESS = "2B:B2:02:04:FD:E2" 
UART_TX_UUID = "6E400003-B5A3-F393-E0A9-E50E24DCCA9E" 
UART_RX_UUID = "6E400002-B5A3-F393-E0A9-E50E24DCCA9E"
UART_SERVICE_UUID = "0000ffe0-0000-1000-8000-00805f9b34fb"
UART_TX_RX_UUID   = "0000ffe1-0000-1000-8000-00805f9b34fb"



import sys
import traceback
# CRITICAL WIN11 FIX: Force Multi-Threaded Apartment (MTA) state 
# This must happen BEFORE importing bleak to unblock the Windows API.
if sys.platform == "win32":
    import ctypes
    # CoInitializeEx(None, COINIT_MULTITHREADED)
    ctypes.windll.ole32.CoInitializeEx(None, 0x0) 

from bleak import BleakScanner, BleakClient
from bleak.exc import BleakError

UART_TX_RX_UUID = "0000ffe1-0000-1000-8000-00805f9b34fb"

async def main():
    print("Performing fresh scan for Yahboom Module...")
    device = await BleakScanner.find_device_by_filter(
        lambda d, ad: d.name and ("BL" in d.name or "YahBoom" in d.name or "HC" in d.name),
        timeout=7.0
    )
    
    if not device:
        print("Device not found. Cycle your module's power and try again.")
        return

    print(f"Found: {device.name} [{device.address}].")
    print("Initiating explicit connection bypass...")

    # Bypassing 'async with' context manager to intercept the raw exception
    client = BleakClient(device, timeout=15.0, use_cached_services=True)
    
    try:
        # Force explicit manual connection
        await client.connect()
        
        if client.is_connected:
            print("\n Bypass Successful! Connected to Yahboom module.")
            print("The hardware LED should now be SOLID red.")
            
            payload = "HELLO WIN11 FORCE"
            print(f"Streaming data packet: {payload}")
            
            # response=False is mandatory for old CC2541 transparent UART chips
            await client.write_gatt_char(UART_TX_RX_UUID, payload.encode('utf-8'), response=False)
            print("Data written successfully!")
            
            # Give hardware buffer time to empty
            await asyncio.sleep(2.0)
            
    except BleakError as e:
        print(f"\n[Bleak Error]: {e}")
        print("Windows is rejecting the low-level connection handle.")
    except Exception as e:
        print("\n=== SYSTEM ERROR DETAILS ===")
        print(f"Error Type: {type(e).__name__}")
        print(f"Error Message: {e}")
        print("\nFull Stack Trace:")
        traceback.print_exc()
        print("============================\n")
    finally:
        # Always clean up the handle to prevent locking the device in a ghost state
        if client.is_connected:
            print("Disconnecting and cleaning up channel...")
            await client.disconnect()
            print("Disconnected safely.")

if __name__ == "__main__":
    asyncio.run(main())



# async def main():
#     print("Searching for Yahboom Bluetooth module...")
#     devices = await BleakScanner.discover(timeout=6.0)
    
#     target_address = None
#     for d in devices:
#         # Yahboom default names usually contain "BT", "HC-08", "CC2541", or "Yahboom"
#         print(f"Found device: {d.name} [{d.address}]")
#         if d.name and ("BL" in d.name or "YahBoom" in d.name or "HC" in d.name):
#             print(f"Found target device: {d.name} [{d.address}]")
#             target_address = d.address
#             break

#     if not target_address:
#         print("Yahboom module not found. Make sure its red LED is blinking fast!")
#         return

#     print(f"Connecting to {target_address}...")
    
#     # Use a direct client block to maintain connection state
#     async with BleakClient(target_address, timeout=10.0) as client:
#         if client.is_connected:
#             print("Successfully Connected! Yahboom LED should now be solid.")
            
#             # Send a test payload (must be converted to bytes)
#             message = "HELLO YAHBOOM"
#             print(f"Sending data: {message}")
            
#             # write_type="without_response" matches transparent transmission constraints
#             await client.write_gatt_char(UART_TX_RX_UUID, message.encode('utf-8'), response=False)
#             print("Data sent successfully!")
            
#             # Keep the connection open briefly so the hardware serial can finish piping data
#             await asyncio.sleep(2.0)
#         else:
#             print("Failed to establish a stable connection.")

# if __name__ == "__main__":
#     asyncio.run(main())





# def handle_rx(sender, data):
#     print(f"Received: {data.decode('utf-8')}")


# async def run_uart():
#     async with BleakClient(DEVICE_MAC_ADDRESS, timeout=8.0) as client:
#         print(f"Connected: {client.is_connected}")
        
#         # Start listening for serial data via BLE notifications
#         await client.start_notify(UART_TX_UUID, handle_rx)
        
#         # Send serial data over BLE
#         message = "Hello, Device!\n"
#         await client.write_gatt_char(UART_RX_UUID, message.encode('utf-8'))
        
#         await asyncio.sleep(5)  # Keep connection alive to receive replies
#         await client.stop_notify(UART_TX_UUID)

# asyncio.run(run_uart())
