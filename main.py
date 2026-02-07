#part one

odd_num = int(input("Enter a odd number: "))
odd_nums = [x for x in range(1,odd_num+1) if x%2!=0]
print(odd_nums)

#part two

fruits = ["banana","grape","orange","pineapple"]
Fruits = [y.capitalize() for y in fruits ]
print(Fruits)