import datetime

now = datetime.datetime.now()

print(now.year) #kuvab praeguse aasta
print(now.month) #kuvab kuu
print(now.day) #kuvab päeva
print(now.hour) #kuvab tunni

weekday = now.strftime("%A")
weekday = now.strftime("%a")
print(weekday)

