pwd=input("Enter your password:")
ln=len(pwd)
def check_length():
    if ln>= 8:
        return "yes"
    else:
        return "no"

def check_upper():
    for chrc in range(ln):
        if pwd[chrc].isupper()==True:
            return "yes"
    return "no"

    
def check_digits():
    for chrc in range(ln):
        if pwd[chrc].isdigit()==True:
            return "yes"
    return "no"

def check_lower():
    for chrc in range(ln):
        if pwd[chrc].islower()==True:
            return "yes"
    return "no"


def check_strength():
    if check_lower()==check_digits()==check_upper()==check_length()=="yes":
        return "valid"
if check_strength()=="valid":
    print("Password is valid")
else:
    print("Password is Invalid")
    
score=0
if check_lower()=="yes":
    score=score+1
if check_upper()=="yes":
    score=score+1
if check_digits()=="yes":
    score=score+1
if check_length()=="yes":
    score=score+1
        


if score==4:
    print("Password strength = Strong")
if score==3:
    print("Password strength = Medium")
if score==2:
    print("Password strength = Weak")
if score==1:
    print("Password strength = Very Weak")
        
        
          
