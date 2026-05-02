import jwt
import datetime

class JWTAuth:
    def __init__(self, secret_key):
        self.secret_key = secret_key

    def generate_token(self, user_id, expires_in=3600):
        payload = {
            'user_id': user_id,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(seconds=expires_in)
        }
        return jwt.encode(payload, self.secret_key, algorithm='HS256')

    def verify_token(self, token):
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=['HS256'])
            return payload['user_id']
        except jwt.ExpiredSignatureError:
            return 'Token expired'
        except jwt.InvalidTokenError:
            return 'Invalid token'

# Misol foydalanuvchi yaratish
user_id = 1

# JWT autentifikatsiya tizimini yaratish
auth = JWTAuth('secret_key')

# Token yaratish
token = auth.generate_token(user_id)

# Tokenni tekshirish
print(auth.verify_token(token))  # 1
print(auth.verify_token('invalid_token'))  # Invalid token
print(auth.verify_token('expired_token'))  # Token expired
