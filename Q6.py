# program to take a list in reduce and gives minimum element 


def    larg(data):
    no=[]
    for i in data:
        no.append(i)
    no.sort()
    ans=no.pop(0)
    return ans



def reduceX(task,element):
    sum=0    
    sum=task(element)
    return sum
    
    

list_sq=lambda   work,data : reduceX(work,data)


def main():

    num_list=[]

    times=int(input("how much elements do you want to add :"))
    

    for i in range(0,times):
        ele=int(input("enter a numbers to apped in list  : "))
        num_list.append(ele)
    print("the elements in list are :",num_list)


    ret=list_sq(larg,num_list)
    print("the minimum number in list is :",ret)

if __name__=="__main__":
    main()        