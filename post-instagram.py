import requests

access_token = "your_instagram_access_token"
instagram_account_id = "your_instagram_business_account_id"

url = f"https://graph.facebook.com/v17.0/{instagram_account_id}/media"
payload = {
    "caption": "Hello Instagram! 🚀 Posted via Python",
    "image_url": "https://example.com/sample.jpg",
    "access_token": access_token
}

res = requests.post(url, data=payload)
print(res.json())

