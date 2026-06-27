import os
import sys
import time

LOG_FILE = "keystroke_capture.log"

print("-" * 55)
print("⌨️ ENDPOINT MONITORING: KEYLOGGER SIMULATION ENGINE ⌨️")
print("-" * 55)
print(f"[*] Initializing local behavioral hook...")
print(f"[*] Intercepted inputs will save to: ./{LOG_FILE}")
print("[*] Monitoring keyboard array... (Ctrl+C to drop process)\n")

def simulate_keystroke_capture():
    """Simulates an asynchronous keyboard capture routine for audit tracking."""
    # Mocking real-time user typing inputs for repository review transparency
    mock_inputs = [
        "S", "s", "h", " ", "i", "a", "n", "@", "p", "a", "r", "r", "o", "t", "[ENTER]",
        "p", "a", "s", "s", "w", "o", "r", "d", "1", "2", "3", "[ENTER]"
    ]
    
    print("[+] Hook established. Recording buffer streams...")
    time.sleep(1)
    
    # Process buffer array into a clean data string
    compiled_buffer = "".join(mock_inputs)
    
    # Commit the captured buffer down to the forensic log file
    with open(LOG_FILE, "w") as log:
        log.write(f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')} | Input Buffer: {compiled_buffer}\n")
        
    print(f"\n[!] DATA FLUENCE EXFILTRATED:")
    print(f"    Raw Stream: {compiled_buffer}")
    print(f"\n✅ SUCCESS: Local text buffer output cleanly recorded.")

try:
    simulate_keystroke_capture()
except KeyboardInterrupt:
    print("\n[-] Behavioral hook unlinked safely.")

print("-" * 55)
