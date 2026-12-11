import hashlib
print(hashlib.sha256(b"pasword123").hexdigest())
print(hashlib.sha256(b"password123").hexdigest())

print("="*65)

x= b"password123"
P="password123".encode()
print(P)
print(list(P))
y= b"something67823"

print(list(x))
print(list(y))

print("="*65)

import bcrypt
password = b"password123"

# generate a salt which is a random value
salt = bcrypt.gensalt()

# create a hash value using the password and salt
hsh = bcrypt.hashpw(password, salt)
print(hsh)

print("="*65)

# Generate two different salts 
salt1 = bcrypt.gensalt()
salt2 = bcrypt.gensalt()
# Hash the same password with two different salts
hash1 = bcrypt.hashpw(password, salt1)
hash2 = bcrypt.hashpw(password, salt2)

print("Anna:", hash1)
print("Ben:", hash2)
print("Are hashes equal?", hash1 == hash2)
