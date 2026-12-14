# IP Geolocation Lookup

A Python command-line tool that checks an IP address and looks up where it is, using the [ipgeolocation.io](https://ipgeolocation.io) API.

## Features

- Accepts both **IPv4** and **IPv6** addresses
- Checks input with Python's built-in `ipaddress` module and asks again if the address isn't valid
- Gets geolocation data (country, region, city, coordinates, ISP/ASN, time zone and more) from the ipgeolocation.io v3 API
- Keeps the API key out of the source code by loading it from a `.env` file

## Requirements

- Python **3.10+** (the type hints use the `X | Y` union syntax)
- An ipgeolocation.io API key (free tier available)
- Python packages:
  - `requests`
  - `python-dotenv`

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Daedali/IPGeolocation.git
   cd IPGeolocation
   ```

2. (Optional) Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate        # Linux/macOS
   venv\Scripts\activate           # Windows
   ```

3. Install the dependencies:

   ```bash
   pip install requests python-dotenv
   ```

## Configuration

1. Sign up at [ipgeolocation.io](https://ipgeolocation.io) and copy your API key from the dashboard.
2. Create a file named `.env` in the project folder:

   ```env
   API_KEY=your_api_key_here
   ```

3. Add `.env` to your `.gitignore` so the key never gets pushed to GitHub:

   ```bash
   echo ".env" >> .gitignore
   ```

## Usage

Run the script:

```bash
python ipAddressScope.py
```

Enter an IP address when prompted:

```
Enter IP address: 8.8.8.8
```

If the input isn't a valid IPv4 or IPv6 address, the script asks again:

```
Enter IP address: 999.1.1.1
Please enter a valid IP Address
Enter IP address:
```

The script prints the raw JSON response from the API. Example (abbreviated):

```json
{
  "ip": "8.8.8.8",
  "location": {
    "continent_name": "North America",
    "country_name": "United States",
    "state_prov": "California",
    "city": "Mountain View",
    "latitude": "37.42240",
    "longitude": "-122.08421"
  },
  ...
}
```

## How It Works

| Function | Purpose |
|---|---|
| `get_ip()` | Asks for an IP address and checks it with `ipaddress.ip_address()`. Asks again if the input is invalid. |
| `get_ip_data(ip)` | Builds the request URL with the API key and IP, sends a GET request to the ipgeolocation.io v3 endpoint, and prints the response. |
| `bulk_or_single()` | Menu to choose single or bulk lookup. **Not yet wired into `main()`.** |
| `main()` | Entry point: gets an IP, then looks up its geolocation data. |

## Roadmap

- [ ] Hook up the single/bulk menu (`bulk_or_single()`) in `main()`
- [ ] Bulk IP geolocation (e.g. read IPs from a `.txt` or `.csv` file)
- [ ] Parse the JSON and show a clean, readable summary instead of raw output
- [ ] Handle API errors (bad key, rate limits, network failures)
- [ ] Option to export results to JSON or CSV

## Notes

- The free ipgeolocation.io plan has a daily request limit, so keep that in mind when bulk lookup is added.
- Private and reserved addresses (e.g. `192.168.x.x`, `10.x.x.x`, `127.0.0.1`) are valid IPs but won't return useful location data.
