import random
import string



def generate_password():
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    num = string.digits
    symbols = string.punctuation
    p_maker=lower+upper+num+symbols
    print("Welcome to the Command-Line Password Generator!")
    
    # --- YOUR CODE HERE ---
    #ASK FOR LENGTH OF THE PASSWORD
    try:
        length=int(input("WHAT IS THE LENGTH OF THE PASSWORD THAT YOU NEED?(MIN=8)"))
    except ValueError:
        print("ENTER NUMBER ONLY")
        return generate_password()


    if(length<8):
        print("REMEMBER! MIN WORDS=8")
        return generate_password()
    while True:
        password=random.choices(p_maker,k=length)
        if (any(c in password for c in lower) and
        any(c in password for c in upper) and
        any(c in password for c in num) and
        any(c in password for c in symbols)):
                return "".join(password)
    
    
    

if __name__=="__main__":
    pasw=generate_password()
    print(pasw)
#THANKS FOR USING THE PASSWORD GENERATOR