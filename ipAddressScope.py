import ipaddress
import requests
import os
import json
from dotenv import load_dotenv
load_dotenv()
api_key = os.environ["API_KEY"]


            
def get_ip(): #get user input for valid ip address
    try:
        ip = ipaddress.ip_address(input("Enter IP address: " )) #checks if ip address is valid
        #print("your ip is", ip) #test statemnt
        return ip

        
    except ValueError: #error handling if ip is not valid ip
        print("Please enter a valid IP Address")
        return get_ip() #restarts the program
    
def get_ip_data(ip: ipaddress.IPv4Address | ipaddress.IPv6Address): #get location data from geolocation api
    #print(repr(api_key))
    url = "https://api.ipgeolocation.io/v3/ipgeo?apiKey="+ str(api_key) +"&ip="+ str(ip)
    
    headers = {
    }
    response = requests.request("GET", url, headers=headers, data={})
    print(response.text)


def bulk_or_single():
    while True:
        try:
            choice = int(input("Options for geolocation: \n 1 Single IP geolocation \n 2 Bulk IP Geolocation \n" ))
            if choice == 1:
                get_ip()
                break
            elif choice == 2:
                print("Initiating Bulk IP Geolocation")
                break
            else:
                print("Number out of range")
        except ValueError:
            print("Please enter a number (1 or 2) and press Enter")
            continue

def main():
    ip = get_ip()
    #print("not broken yet")
    get_ip_data(ip)

if __name__ == "__main__":
    main()
