class employee:
    def __init__(self):
        print("employee created")
    def __del__(self):
        print("destructer")
def create_obj():
    print("making pro")
    obj=employee()
    print("func end")
    return obj()
obj=create_obj()