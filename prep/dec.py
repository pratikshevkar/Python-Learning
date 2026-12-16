
def ant(func):
    def wrap():
        print("befo")
        func()
        print("aft")
    return wrap





@ant
def gr():
    print("working")

gr()