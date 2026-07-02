# program to take a list in reduce and gives addditionof all elements

from functools import reduce

def add(num1,num2):
    return num1+num2

list_sq=lambda work_to_do, data : reduce(work_to_do,data)


def main():

    num_list=[]

    times=int(input("how much elements do you want to add :"))
    

    for i in range(0,times):
        ele=int(input("enter a numbers to apped in list  : "))
        num_list.append(ele)
    print("the elements in list are :",num_list)


    ret=list_sq(add,num_list)
    print("addiion of all elements are :",ret)

if __name__=="__main__":
    main()        