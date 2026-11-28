def area(width, height):
    return width * height
print(area(5, 3), area(10, 10), area(2.5, 4))



def full_name(first, last):
    first = first.strip().title()
    last = last.strip().title()
    return f"{first} {last}"
    
print(full_name("  aysel", "MAMMADOVA "))
print(full_name("elvin", "aliyev"))



def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
for i in range(1, 11):
    print(i, is_even(i))