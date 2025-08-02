class employee:
    def __init__(self):
        print("employee created")
    def __del__(self):
        print("destructer called")
def abc():
    print("making object")
    ob = employee()
    print("function end")
    return ob
ob = abc()























