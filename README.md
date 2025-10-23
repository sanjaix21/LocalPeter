# LocalPeter
![](./localPeter.png)
LocalPeter is a custom project aiming to **enable true local-only control** of Tuya-based smart bulbs (like the Havells Glamax) without relying on Tuya cloud services or internet connectivity.

***

## Motivation

Tuya cloud ecosystem enforces internet and cloud-based pairing/control for device provisioning, which limits full local control and causes privacy, latency, and dependency issues.

This project was born out of frustration with forced cloud reliance and seeks to:

- Pair and control bulbs entirely over local networks
- Bypass the need for constant internet or Tuya cloud access
- Provide dynamic IP detection and control using device ID and local key
- Sync ambient screen colors directly to the smart bulb in real-time

***

## Journey \& Key Learnings

1. **Device Discovery \& Local Key Retrieval:**
    - Used official Tuya IoT developer platform to get device ID and local key.
    - Discovered devices over LAN via TinyTuya scan after pairing via the official app.
2. **Challenges:**
    - Pairing requires the official mobile app with internet to register device and provision the WiFi.
    - Bulbs broadcast temporary access point during pairing, which laptop tools can't interact with directly.
    - IP addresses are dynamically assigned via DHCP, change frequently—necessitating discovery scans before control.
    - Newer Tuya bulbs require downloading and loading device function JSON schemas for command compatibility.
3. **Current State:**
    - Successfully controlled bulb locally using TinyTuya with dynamic IP and local key.
    - Created screen color sync application (`main.py`) that captures dominant colors and sends updates to bulb in real time.

***

## How It Works

- **Initial Pairing:**
Performed once with official app + internet to configure bulb on local WiFi and register it.
- **Local Control:**
    - Script scans LAN to find current IP using device ID.
    - Uses local key and DP schema for secure, encrypted control.
    - Sends color and brightness data matched from live screen captures.

***

## Usage

- Run the provided `main.py` script to instantly sync screen colors to the smart bulb.
- Ensure your laptop and bulb are on the same WiFi network.
- `main.py` dynamically acquires the bulb IP and uses the stored device ID and local key for control.

***

## Next Steps / Contributions Welcome

- Explore flashing custom firmware to remove cloud dependence entirely.
- Improve hotspot pairing and offline provisioning methods.
- Expand support for more Tuya devices and effects.
- Enhance reliability of LAN discovery and scripting.

***

## License

MIT License

***

If you want, I can help generate a polished markdown README file based on this summary that you can include in your LocalPeter repo.

