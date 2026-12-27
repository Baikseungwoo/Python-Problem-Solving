### 1차원 배열 (배열을 사용해 봅시다.)

## 1	10807	개수 세기		133298	218025	61.597%
# 배열을 입력받고 v를 찾는 문제
a = int(input())
b = list(map(int, input().split()))
c = int(input())
print(b.count(c))

## 2	10871	X보다 작은 수		227402	413069	54.463%
# 배열을 입력받고 X보다 작은 수를 찾는 문제
n,x = map(int, input().split())
a = list(map(int, input().split()))
b = []
for i in a:
    if i <x:
        b.append(i)
print(*b)

## 3	10818	최소, 최대		228184	491504	45.091%
# 최솟값과 최댓값을 찾는 문제
n = int(input())
a = list(map(int, input().split()))
print(f'{min(a)} {max(a)}')

## 4	2562	최댓값		199921	428914	45.811%
# 최댓값이 어디에 있는지 찾는 문제
a = []
for i in range(9):
    a.append(int(input()))
print(max(a))
print(a.index(max(a))+1)

## 5	10810	공 넣기		78591	149915	52.369%
# 배열에 값을 쓰는 문제
n,m = map(int, input().split())
a = [0]*n
for i in range(m):
    i,j,k = map(int, input().split())
    for x in range(i,j+1):
        a[x-1] = k
print(*a)

## 6	10813	공 바꾸기		74777	119147	62.894%
# 배열의 값을 교환하는 문제
n,m = map(int, input().split())
a = list(range(1,n+1))
for i in range(m):
    x,y = map(int, input().split())
    p = a[x-1]
    a[x-1] = a[y-1]
    a[y-1] = p
print(*a)

## 7	5597	과제 안 내신 분..?	다국어	103621	198560	51.882%
# 과제 제출 기한이 지났습니다.
a = [0]*30
for i in range(28):
    x = int(input())
    a[x-1] = x
b = []
for i,x in enumerate(a):
    if x ==0:
        b.append(i+1)
print(*b, sep="\n")

## 8	3052	나머지	다국어	165101	282679	58.119%
# 배열을 활용하여 서로 다른 값의 개수를 찾는 문제
a = []
for i in range(10):
    x = int(input())
    a.append(x%42)
print(len(set(a)))

## 9	10811	바구니 뒤집기		68136	128681	52.946%
# 배열을 뒤집는 문제
n,m = map(int, input().split())
a = list(range(1,n+1))
for i in range(m):
    x,y = map(int, input().split())
    a[x-1:y] = a[x-1:y][::-1]
print(*a)

## 10	1546	평균	스페셜 저지	187830	365021	50.851%
# 평균을 조작하는 문제
n = int(input())
a = list(map(int, input().split()))
m = max(a)
b = list(map(lambda x: x/m*100, a))
print(sum(b)/len(b))