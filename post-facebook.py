import requests

page_id = "your_page_id"
access_token = "your_facebook_page_access_token"

url = f"https://graph.facebook.com/{page_id}/feed"
payload = {"message": "Hello Facebook! 🚀 Posted via Python", "access_token": access_token}

res = requests.post(url, data=payload)
print(res.json())

