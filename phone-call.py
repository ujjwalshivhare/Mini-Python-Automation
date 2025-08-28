from twilio.rest import Client

account_sid = "your_account_sid"
auth_token = "your_auth_token"
client = Client(account_sid, auth_token)

call = client.calls.create(
    twiml='<Response><Say>Hello, this is an automated call from Python!</Say></Response>',
    to="+919876543210",     # Your number
    from_="+1234567890"     # Twilio number
)

print("📞 Call initiated, SID:", call.sid)

