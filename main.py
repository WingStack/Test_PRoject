from fastapi import FastAPI, Request
from starlette.responses import Response
from twilio.twiml.messaging_response import MessagingResponse
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

@app.get("/")
def home():
    return {"message": "HVAC SMS Bot is live"}

@app.post("/webhook/sms")
async def receive_sms(request: Request):
    form = await request.form()
    incoming_msg = form.get("Body", "")
    from_number = form.get("From", "")

    print(f"Message from {from_number}: {incoming_msg}")

    # Reply back
    response = MessagingResponse()
    response.message("Hey! Thanks for reaching out to Arctic Air HVAC. What issue are you dealing with today?")

    return Response(content=str(response), media_type="application/xml")