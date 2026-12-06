import ipaddress
import requests
import os
import json
from dotenv import load_dotenv
load_dotenv()
api_key = os.environ["API_KEY"]


def getIP(): #get user input for valid ip address
    try:
        ip = ipaddress.ip_address(input("Enter IP address: " )) #checks if ip address is valid
        #print("your ip is", ip) #test statemnt
        return ip

        
    except ValueError: #error handling if ip is not valid ip
        print("Please enter a valid IP Address")
        return getIP() #restarts the program
    
def getIpData(ip: ipaddress.IPv4Address | ipaddress.IPv6Address): #get location data from geolocation api
    #print(repr(api_key))
    url = "https://api.ipgeolocation.io/v3/ipgeo?apiKey="+ str(api_key) +"&ip="+ str(ip)
    
    headers = {
    }
    response = requests.request("GET", url, headers=headers, data={})
    print(response.text)




def main():
    ip = getIP()
    #print("not broken yet")
    getIpData(ip)

if __name__ == "__main__":
    main()
