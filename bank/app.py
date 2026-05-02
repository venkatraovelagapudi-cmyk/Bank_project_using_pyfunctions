# tables
accounts={124:'1234',
          1235:'1355'}
users={124:{'username':"Babu", 'email':'srinubabu911@gmail.com','balance':1000},
       1235:{'username':"srniu", 'email':'srinu@gmail.com','balance':5000}
       }

# define all functions
def login(account_no:int,password:str)->bool:
    print("Login Page")
    if account_no in accounts:  #CHECK WHEATHER ACCOUNT NO EXSISTS IN ACCCOUNT TABLE
        if accounts[account_no]==password:
            return True
        else:
            return False

def register(user_name:str,email:str,password:str,balance:int)->bool:
    print("Register Page")
    pass

def get_balance(account_no:int)->int:
    if account_no in users:
        return users[account_no]['balance']
    else:
        return "Account not Found"
        
def withdraw(account_no:int,withdraw_amount:int)->str:
    if account_no in users:
        curr_amount=users[account_no]['balance']
        #check suuficent amount
        if curr_amount>=withdraw_amount:
            users[account_no]['balance']-=withdraw_amount
            return f"{withdraw_amount} Withdraw sucessful and currect balance is {users[account_no]['balance']}"
        else:
            return "Insuffficient Balance"
    else:
        return "Account not exsists in Database"

def deposite(account_no:int,deposite_amount:int)->str:
    if account_no in users:
        #check suuficent amount
        if depos_amount>0:
            users[account_no]['balance']+=deposite_amount
            return f"{deposite_amount} Deposite sucessful and currect balance is {users[account_no]['balance']}"
        else:
            return "Enter valid Amount"
    else:
        return "Account not exsists in Database"

def transfer(from_account:int,to_account:int,transfer_amount:int)->str:
    pass

def mini_statement(account_no:int)->str:
    pass

def logout():
    print("Login page")
    pass

##
if __name__=="__main__":
    print("Welcome to the small scale bank")
    print("Select Your operation:\n 1.Login \n 2. Register")
    choice=int(input("Select your operation"))
    #CALLIING LOGIN FUNCTION 
    if choice==1:
        account=int(input("Enter your account no:"))
        password=input("enter your password:")
        login_val = login(account,password)
        while login_val:
            print("Select Your Option: \n 1.Get Balance \n 2. Withdraw \n 3. Deposite \n 4. Transfer \n 5.Mini-statement \n 6. Logout")
            choice=int(input("Enter your Option:"))
            if choice==1:
                login_val=login(account_no=account,password=password)
                print("Cuurent balance:",get_balance(account_no=account))
            elif choice==2:
                amount=int(input("Enter Withdraw amount"))
                print(withdraw(account_no=account,withdraw_amount=amount))
            elif choice==3:
                depos_amount=int(input("Enter your amount"))
                print(deposite(account_no=account,deposite_amount=depos_amount))
            elif choice==4:
                print("under develpopment process")
            elif choice==5:
                print("under develpopment process")
            elif choice==6:
                exit()
            else:
                print("Enter a valid Option")
    elif choice==2:
        #register("Venkatrao","venkat@gmail.com","venkat@123",1500)
        register(1,1,1,1)
    else:
        print("Please Enter Valid Operation")
            