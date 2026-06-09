from zxcvbn import zxcvbn
from getpass import getpass
import bcrypt

def check_strength(password):
    result = zxcvbn(password)
    score = result["score"]
    if score == 3:
        response = "Strong enough, Score of 3"
    elif score == 4:
        response = "Very strong password, Score of 4"
    else:
        feedback = result.get("feedback")
        warning = feedback.get("warning")
        suggestions = feedback.get("suggestions")
        response = "Weak password, Score of " + str(score)
        response += "\nwarning: " + warning
        response += "\nSuggestions: "
        for suggestion in suggestions:
            response += " " + suggestion
    return response

def hash_pwd(password):
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed

def verify_pwd(pwd_attempt, hashed_pwd):
    if bcrypt.checkpw(pwd_attempt.encode(), hashed_pwd):
        return "Password is correct. Access granted"
    return "Incorrect password. Access denied"

if __name__ == "__main__":
    while True:
        password1 = getpass("Enter a password to check strength: ")
        print(check_strength(password1))
        if check_strength(password1).startswith("Weak"):
            print("Choose a stronger password")
        else:
            break

    hashed_password = hash_pwd(password1)
    print("Hashed password: ", hashed_password)
    attempt = getpass("Re-enter password to verify: ")
    print(verify_pwd(attempt, hashed_password))