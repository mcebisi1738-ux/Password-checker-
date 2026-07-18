import re 

def check_password_strength(password):
    score = 0
    
    if len(password) < 8:
        score += 1
    else:
        print("Password length is sufficient.")

    if not re.search(r'[A-Z]', password):
        score += 1
    else:
        print("Password contains uppercase letters.")
    if not re.search(r'[a-z]', password):
        score += 1
        
    else:
        print("Password contains lowercase letters.")

    if not re.search(r'\d', password):
        score += 1
    else:
        print("Password contains digits.") 
    if not re.search(r'[!@#$%^&*()-+]', password):
        score += 1
    else:
        print("Password contains special characters.")
    evaluate_score(score)
    return True

def evaluate_score(score):
    if score == 0:
        print("Password strength: Very Strong")
    elif score == 1:
        print("Password strength: Strong")
    elif score == 2:
        print("Password strength: Moderate")
    else:
        print("Password strength: Weak")

def main():
    password = input("Enter a password to check its strength: ")
    if check_password_strength(password):
        print("The password is strong.")
    else:
        print("The password is weak. It should be at least 8 characters long and include uppercase letters, lowercase letters, digits, and special characters.")

if __name__ == "__main__":
    main()


