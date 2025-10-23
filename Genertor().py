def my_genertor():
    for i in range (10000):
        yield i 

gen = my_genertor()

for j in gen:
    print(j)


    
