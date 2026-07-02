# program to take a list in map and sq. its each elelment

def square(num):
    return num*num

list_sq=lambda work_to_do, data : map(work_to_do,data)


def main():

    num_list=[]

    times=int(input("how much elements do you want to add :"))
    

    for i in range(0,times):
        ele=int(input("enter a numbers to apped in list for its square : "))
        num_list.append(ele)
    print("the elements in list are :",num_list)


    ret=list(list_sq(square,num_list))
    print("elements after doing its square are :",ret)

if __name__=="__main__":
    main()        