import meraki_handler as mh
import json

def fetch_admins(organization_id):
    return mh.meraki_get(f"/organizations/{organization_id}/admins")

def fetch_organizations():
    return mh.get("/organizations")
    
def fetch_organization_id(organization_id):
    return mh.get(f"/organizations/{organization_id}")

def fetch_organization_networks(organization_id):
    return mh.get(f"/organizations/{organization_id}/networks")

def fetch_network_devices(network_id):
    return mh.get(f"/networks/{network_id}/devices")

def fetch_organization_devices(organization_id):
    return mh.get(f"/organizations/{organization_id}/devices")
    
def fetch_organization_statuses(organization_id,additional):
    return mh.get(f"/organizations/{organization_id}/devices/statuses{additional}")

data = fetch_organizations()
org_id = data[1]['id']

data = fetch_organization_networks(org_id)
net_id = data[0]['id']

organization_statuses = fetch_organization_statuses(org_id,"/overview")
print(json.dumps(organization_statuses,indent=4))