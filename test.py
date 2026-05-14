import os
from dotenv import load_dotenv

load_dotenv()
print(os.getenv("MYSQL_USERNAME"))

# Print all environment variables (includes .env vars)

for key, value in os.environ.items():
    print(f"{key} = {value}")