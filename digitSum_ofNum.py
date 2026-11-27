n=int(input("Enter number="))
digit_sum=0
while n>0:
    last_digit=n%10
    digit_sum+=last_digit

    n=(int)(n/10)
print("Digit sum is ",digit_sum)