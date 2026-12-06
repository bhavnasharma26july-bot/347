set1={'orange','mango','banana','kiwi'}
set2={'starfruit','dragonfruit','kiwi','banana',}
answer=input('do you want to add any fruit answer in yes or no' )
ot=input('tell the name of the fruit')
if answer=='yes':
   
    set2.add(ot)
elif answer=='no':
    print('ok')
    print(set1.intersection(set2))  
    print(set1)

print(set1.intersection(set2))  
print(set1)
print(set2)  
import array as arr

a = arr.array('i', [1, 2, 3,4])

print(a.count(3))


a.reverse()

print(*a)