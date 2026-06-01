import hashlib

message = "HELLO"

result = hashlib.sha1(message.encode())

print(result.hexdigest())