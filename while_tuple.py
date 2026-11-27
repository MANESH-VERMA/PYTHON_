li=(1,4,9,16,25,36,49,64,81,100)
value=int(input("Enter Value from tuple to find it's idx"))
idx=0
while idx<10:
    if li[idx]==value:
        print(f"found at idx {idx}")
    idx+=1