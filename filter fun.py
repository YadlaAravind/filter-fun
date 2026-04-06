#filter
a=[10,20,30,40,55,67,90,97,100]
'''for i in (a):
    if i%2==0:
        print(i)'''

'''b=list(filter(lambda a:a%2==0,a))
print(b)'''

#[],() ,{}
'''a=[]
print(type(a))
a=()
print(type(a))
a={}
print(type(a))

a=set()
print(type(a))

'''

a=[ {},[],(),"none"," ",set(),3,3.4,None,5+6j,True,False]
b=list(filter(None,a))
print(b)
