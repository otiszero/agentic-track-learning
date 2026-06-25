import os
import resend
from dotenv import load_dotenv

load_dotenv(override=True)

key = os.environ.get("RESEND_API_KEY")
print("RESEND_API_KEY present:", bool(key), "prefix:", (key[:6] + "...") if key else None)

resend.api_key = key
params = {
    "from": "onboarding@resend.dev",
    "to": "trung.hoang@sotatek.com",
    "subject": "Resend test from deep_research lab",
    "html": "<h1>Resend works</h1><p>This confirms the <strong>send_email</strong> tool is wired to Resend.</p>",
}

try:
    response = resend.Emails.send(params)
    print("SUCCESS:", response)
except Exception as e:
    print("ERROR type:", type(e).__name__)
    print("ERROR:", repr(e))
