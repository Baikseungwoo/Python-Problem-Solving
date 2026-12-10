### 조건문 (if 등의 조건문을 사용해 봅시다.)

## 1  1330	두 수 비교하기		295304	600815	50.042%
# 두 수를 비교한 결과를 출력하는 문제
a, b = map(int, input().split())
if a > b:
    print(">")
elif a < b:
    print("<")
else:
    print("==")

## 2	9498	시험 성적		288769	526053	54.949%
# 시험 점수를 성적으로 바꾸는 문제
a = int(input())
if 90<=a<=100:
    print("A")
elif 80<=a<=89:
    print("B")
elif 70<=a<=79:
    print("C")
elif 60<=a<=69:
    print("D")
else:
    print("F")

## 3	2753	윤년		263868	503961	51.886%
# 윤년을 판별하는 문제
a = int(input())
if a%4==0 and a%100!=0:
    print(1)
elif a%400==0:
    print(1)
else:
    print(0)


## 4	14681	사분면 고르기	다국어	218669	361578	60.995%
# 점이 어느 사분면에 있는지 알아내는 문제
a = int(input())
b = int(input())
if a>0 and b>0:
    print(1)
elif a>0 and b<0:
    print(4)
elif a<0 and b>0:
    print(2)
else:
    print(3)

## 5	2884	알람 시계	다국어	240236	621050	38.379%
#시간 계산 문제
a,b = map(int, input().split())
if b>=45:
    print(f'{a} {b-45}')
elif b<45 and a!=0:
    print(f'{a-1} {60-(45-b)}')
else:
    print(f'{23} {60-(45-b)}')


## 6	2525	오븐 시계		162317	414382	38.631%
# 범위가 더 넓은 시간 계산 문제
a,b = map(int, input().split())
c = int(input())
A = a + (b+c)//60
B = (b+c)%60
if A<24:
    print(f'{A} {B}')
else:
    print(f'{A%24} {B}')


## 7	2480	주사위 세개		161537	340240	47.172%
# 조건에 따라 상금을 계산하는 문제
a,b,c = map(int, input().split())
if a==b==c:
    print(10000+a*1000)
elif a!=b and b!=c and a!=c:
    print(max(a,b,c)*100)
else:
    if a==b:
        print(1000+a*100)
    else:
        print(1000+c*100)