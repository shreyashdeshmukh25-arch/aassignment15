# program to take a list in filter and gives odd no

def odd(num):
    return num%2!=0

list_sq=lambda work_to_do, data : filter(work_to_do,data)


def main():

    num_list=[]

    times=int(input("how much elements do you want to add :"))
    

    for i in range(0,times):
        ele=int(input("enter a numbers to apped in list and to check odd number : "))
        num_list.append(ele)
    print("the elements in list are :",num_list)


    ret=list(list_sq(odd,num_list))
    print("the odd elements in list are :",ret)

if __name__=="__main__":
    main()        