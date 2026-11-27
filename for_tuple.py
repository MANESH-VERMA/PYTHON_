l=(1,4,9,16,25,36,49,64,81,100)
value=int(input("Enter value from tuple to find it's idx="))
idx=0
for i in l:
    if i==value:
        print(f"idx found at {idx}")

    idx+=1