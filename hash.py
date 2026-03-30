import hashlib
import sys

def hash_file(filename):
    with open(filename, "rb") as f:
        data = f.read()
    md5 = hashlib.md5(data).hexdigest()
    sha1 = hashlib.sha1(data).hexdigest()
    sha256 = hashlib.sha256(data).hexdigest()

    return md5 , sha1, sha256

if __name__ == "__main__" :

    filename = sys.argv[1]
    md5, sha1, sha256 = hash_file(filename)
    print(f"File: {filename}")
    print(f'md5: {md5}')
    print(f"sha1: {sha1}")
    print(f"sha256: {sha256}")
    
