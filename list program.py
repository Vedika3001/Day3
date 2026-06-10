name = ["vedika","sanika","samiksha","tanvi","asmita"];
print(name);

fruits=['Apple','Banana','Mango'];
print(fruits[0]);
print(fruits[1]);


fruits=['Apple','Banana','Mango'];
fruits [1]='orange'
fruits[1:3]=['kiwi','grapes']
fruits.insert(1,'peach')
fruits.extend(['plum'])
print(fruits)


name=["vedika","sanika","samiksha","tanvi","asmita"];
name.remove("sanika")
print(name)

name.pop(1)
print(name)

name=["vedika","samikshaa","sanika","tanvi","asmita"];
print(len(name))
copy_name=name.copy()
print(copy_name)
len(name)
print(name)
name.sort()
print(name)
name.reverse()

day=('mon','tue','wed')
print(day[1])
print(day[-2])

week =('mom','tue','wed','fri','sat')
week_list= list(week)
week_list[1]='monday'
#print(week_week_list)
week_2=tuple(week_list)
print(week_2)
