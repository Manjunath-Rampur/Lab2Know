#Write a python program to count the number of different datatypes present in the list.
l=[10,20,2.5,(2+3j),'mysql']
ci=0
cf=0
cc=0
cs=0
for i in l:
    if type(i)==int:
        ci+=1
    elif type(i)==float:
        cf+=1
    elif type(i)==complex:
        cc+=1
    elif type(i)==str:
        cs+=1
print(f"No of ints in the list {ci}")
print(f"No of floats in the list {cf}") 
print(f"No of complexes in the list {cc}") 
print(f"No of strings in the list {cs}")                      