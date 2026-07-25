apple=80
egg=70     #各食物的熱量
milk=120
bread=250

x=int(input('蘋果:'))
y=int(input('雞蛋:'))
z=int(input('牛奶:'))   #讓使用者輸入共吃了幾份
w=int(input('麵包:'))

total=(apple*x)+(egg*y)+(milk*z)+(bread*w)
print('今日總熱量為:',total)

if total<500:
    print('偏少')
elif 500<total<800:
    print('適中')
else:
    print('偏多')