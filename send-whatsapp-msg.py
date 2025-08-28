from twilio.rest import Client

account_sid = "your_account_sid"
auth_token = "your_auth_token"
client = Client(account_sid, auth_token)

message = client.messages.create(
    body="Hello! This is a WhatsApp message sent via Python 🚀",
    from_="whatsapp:+14155238886",   # Twilio WhatsApp sandbox number
    to="whatsapp:+919876543210"
)

print("✅ WhatsApp message sent:", message.sid)

