import time

# 1. Spam Words (Naam check karne ke liye)
spam_keywords = ["dhani", "recovery", "loan", "agent", "fraud"]

# 2. Spam Number Patterns (Number check karne ke liye)
# Note: startswith() check karne ke liye isko '()' yaani Tuple mein rakhna padta hai
spam_prefixes = ("1600", "1800", "+911600", "+911800") 

def check_spam(caller_input):
    # Pehle check karo ki kya number 1600 ya 1800 se SHURU hota hai?
    if caller_input.startswith(spam_prefixes):
        return True
        
    # Agar number nahi, toh check karo ki naam mein kachra hai kya?
    input_lower = caller_input.lower()
    for word in spam_keywords:
        if word in input_lower:
            return True
            
    return False  # Dono mein nahi fasa, toh safe hai

print("=== SPAM CALL DEFENDER 3.0 (PATTERN RECOGNITION) ===")
print("(Band karne ke liye 'exit' likhein)\n")

while True:
    caller = input("Number ya Naam daal bhai: ")
    
    if caller.lower() == "exit":
        print("System Shutdown. Bye!")
        break
        
    print("Pattern check ho raha hai...")
    time.sleep(1)
    
    if check_spam(caller):
        print(f"🚨 ALERT: '{caller}' ka pattern SPAM hai! Direct Block maar.")
        print("Action: Auto-Blocked.\n")
    else:
        print(f"✅ Safe: '{caller}' normal lag raha hai. Phone utha le.\n")
