lock_state = "UNLOCKED" #Lock is unlocked by default
set_mode = False #Set_mode set to falce by default
button = "null" #Defines variable that stores if SET is pressed

def set_mode_setting(): #Function for setting the lock into SET mode
    global set_mode
    global button
    while set_mode == False:
        button = input("Press/write SET to input code:")
        if button == "SET" and lock_state == "UNLOCKED":
            set_mode = True
            lock_code_setting() #If lock is unlocked call the function for locking the lock
        elif button == "SET" and lock_state == "LOCKED":
            set_mode = True
            lock_unlock() #If lock is locked call the function for unlocking the lock

def lock_code_setting(): #Function that inputs and stores the 4 digit lock code    
    global lock_code
    global set_mode
    global lock_state
    lock_code = input("Enter a 4-digit code:") #User set 4-digit pincode for the lock
    if len(lock_code) != 4 or lock_code.isdigit() == False: #Check that code is 4 digits
        print("Code must contain only numbers and be 4 digits long")
        set_mode = False
        set_mode_setting() 
    else:
        lock_state = "LOCKED"
        print("LOCKED")
        set_mode = False
        set_mode_setting()

def lock_unlock(): #Function that unlocks the lock and calls for the first function after it is done
    global lock_state
    global set_mode
    global lock_code
    code_check = input("Enter the 4-digit code:")
    if lock_code == code_check:
        lock_state = "UNLOCKED"
        print ("UNLOCKED")
        del lock_code
        set_mode = False
        set_mode_setting()
    elif lock_code != code_check:
        set_mode = False
        print("WRONG CODE")
        set_mode_setting()

set_mode_setting()