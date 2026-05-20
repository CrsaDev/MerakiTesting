import requests
from dotenv import load_dotenv
import os

load_dotenv()
URI = "https://api.meraki.com/api/v1"
API_KEY = os.getenv('TOKEN')

AUTH = {
    'Authorization': f"Bearer {API_KEY}",
    'Content-Type': "application/json",
    'Accept': "application/json"
}

def get(path):
    response = requests.get(URI+path,headers=AUTH)
    if (response.status_code == 200):
        return response.json()
    else:
        print(f"There was an error fetching the desired resource: {response.status_code}")
        return None
    
def post(path,body):
    response = requests.post(URI+path,headers=AUTH, data=body)
    if(response.status_code == 201):
        return response.json()
    else:
        print(f"There was an error inserting the data: {response.status_code}")
