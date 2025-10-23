tl = int(input("Enter the totall number of working day "))
at = int(input("Enter number of days present "))
per = (at / tl)*100
print("Percentage of present ",str(int(per)) + "%")
if per >= 75:
    print("You are eligible")
else:
    print("You are not eligible")