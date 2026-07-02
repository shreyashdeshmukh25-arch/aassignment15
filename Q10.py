# program to take a list in filter and gives the count of even no in list

def even(num):
    return num%2==0

list_sq=lambda work_to_do, data : filter(work_to_do,data)


def main():

    num_list=[]

    times=int(input("how much elements do you want to add :"))
    

    for i in range(0,times):
        ele=int(input("enter a numbers to apped in list and to check evev number : "))
        num_list.append(ele)
    print("the elements in list are :",num_list)


    ret=list(list_sq(even,num_list))
    ret=len(ret)
    print("the count of even number in list are :",ret)

if __name__=="__main__":
    main()        