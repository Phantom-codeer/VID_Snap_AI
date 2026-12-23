import os
from dotenv import load_dotenv

# The key is read from the environment or a local .env file. Never commit it.
load_dotenv()

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
