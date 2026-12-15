### 반복문 (for, while 등의 반복문을 사용해 봅시다.)

## 1	2739	구구단		278537	553405	50.600%
# 구구단을 출력하는 문제
a = int(input())
for i in range(1,10):
    print(f'{a} * {i} = {a*i}')

## 2	10950	A+B - 3		237029	401975	58.922%
# A+B를 여러 번 출력하는 문제
a = int(input())
for i in range(a):
    b,c = map(int, input().split())
    print(b+c)

## 3	8393	합	다국어	230089	362235	63.572%
# 1부터 N까지의 합을 구하는 문제. 물론 반복문 없이 풀 수도 있습니다.
a = int(input())
answer = 0
for i in range(1,a+1):
    answer += i
print(answer)

## 4	25304	영수증		118504	213704	55.781%
# 💸
X = int(input())
N = int(input())
total = 0
for i in range(N):
    a,b = map(int, input().split())
    total += a*b
if X == total:
    print("Yes")
else:
    print("No")

## 5	25314	코딩은 체육과목 입니다		94508	150008	63.361%
# 코딩 공부를 잘 하여 이렇게 long long long long...을 칠판에 적는 일이 없도록 합시다.
N = int(input())
if N%4 == 0:
    n = N/4
else:
    n = N//4 + 1
answer = ""
for i in range(int(n)):
    answer += "long "
answer += "int"
print(answer)

## 6	15552	빠른 A+B		188932	414635	45.702%
# 빠르게 입력받고 출력하는 문제
import sys
n = int(input())
for i in range(n):
    a,b = map(int, sys.stdin.readline().rstrip().split())
    print(a+b)

## 7	11021	A+B - 7		186055	374464	49.468%
# A+B를 조금 더 아름답게 출력하는 문제
t = int(input())
for i in range(1,t+1):
    a,b = map(int, input().split())
    print(f'Case #{i}: {a+b}')

## 8	11022	A+B - 8		174743	259038	67.923%
# A+B를 바로 위 문제보다 아름답게 출력하는 문제
t = int(input())
for i in range(1, t+1):
    a,b = map(int, input().split())
    print(f'Case #{i}: {a} + {b} = {a+b}')

## 9	2438	별 찍기 - 1		262934	426771	62.038%
# 별을 찍는 문제 1
n = int(input())
for i in range(1,n+1):
    print("*"*i)

## 10	2439	별 찍기 - 2		234960	419198	56.113%
# 별을 찍는 문제 2
n = int(input())
for i in range(1, n+1):
    print(f'{"*"*i:>{n}}')

## 11	10952	A+B - 5		201324	377534	52.993%
# 0 0이 들어올 때까지 A+B를 출력하는 문제
a,b = map(int, input().split())
while a !=0 and b!=0:
    print(a+b)
    a,b = map(int, input().split())

## 12	10951	A+B - 4		188979	511091	36.646%
# 입력이 끝날 때까지 A+B를 출력하는 문제. EOF에 대해 알아 보세요.
import sys
for line in sys.stdin:
    a,b = map(int, line.split())
    print(a+b)