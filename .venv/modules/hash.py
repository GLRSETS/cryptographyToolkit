import hashlib
import os
from pathlib import Path

# text = "hello world"
# hash_object = hashlib.sha256(text.encode())
# hash_digest = hash_object.hexdigest()
# print("SHA hash of ", text, "is ", hash_digest)

def hash_file(file_path):
    h = hashlib.new("sha256")
    with open(file_path, "rb") as file: #rb = read binary
        while True:
            chunk = file.read(1024) #1024 bytes
            if chunk == b"": #reads until file is empty
                break
            h.update(chunk) #updates h with each chunk
    return h.hexdigest()

def verify_integrity(file1, file2):
    hash1 = hash_file(file1)
    hash2 = hash_file(file2)
    print("\nChecking integrity between ", file1, "and ", file2)
    if hash1 == hash2:
        return "File is intact. No modifications have been made"
    return "File has been modified. Possibly unsafe"

if __name__ == "__main__": #the code inside this only runs when running this specific file
    file1 = os.path.relpath("..\\sample_files\\sample.txt",os.path.dirname(__file__))
    file2 = os.path.relpath("..\\sample_files\\file2.jpg",os.path.dirname(__file__))
    file3 = os.path.relpath("..\\sample_files\\file3.jpg",os.path.dirname(__file__))
    file4 = os.path.relpath("..\\sample_files\\rotated.jpg",os.path.dirname(__file__))
    print("SHA hash of file is ", hash_file(file1))
    print(verify_integrity(file2, file3))
    print(verify_integrity(file2, file4))
