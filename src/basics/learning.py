#  Decoractors


# class Animal:
#     @property 
#     def show(self):
#         print("Hellow")

# obj = Animal()
# obj.show() 


#  Create Decorators Koi naam de skteh 

def koinaam(func):
    def wrapper(a,b):
        print("add hoga")
        func(a,b)
        print("After")
    return wrapper


@koinaam
def hello(a , b):
    print(f"Hellow SHivam {a+b} ")
hello(1,2)