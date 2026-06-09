from chat import chat


def main():
    print("CLI Chat Assistant >>> (Exit: type exit )\n ")
    history     = [{
    "role"      : "system",
    "content"   : "You are a helpful assistant. Be concise and clear"    
    }]
    while True  :
        user_input   = input("You : ").strip()
        if user_input.lower() in ["Exit","exit"]:
            print("See you Later!! Byee")
            break
        if not user_input:
            continue
        history.append({
            "role"      : "user",
            "content"   : user_input
        }) 
        print("Assistant : ", end = "", flush = True)
        response   = chat(history)
        history.append({
            "role"      : "assistant", 
            "content"   : response
        })
if __name__ == "__main__":
    main()