import jwt
from dotenv import load_dotenv
from main import SECRET_KEY

load_dotenv()

with open ("./tokens.txt", "r") as f:
    tokens = f.readlines()
    
with open("verified.txt", "w") as verified:
    for token in tokens:
        try:
            decoded = jwt.decode(token.strip(), SECRET_KEY, algorithms=["HS256"])
            print(decoded, file=verified)
        except jwt.exceptions.DecodeError:
            print("Invalid token")
