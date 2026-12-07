## 숫자형은 python에서 정수형 실수형 따로 표기법이나 특별한 표현법이 있는것은 아니라서 skip

## 문자형
# 문자형의 기본적인 표현방식은 보통 : "", '', """ """, ''' ''' 으로 표현된다.

## 문자열에 큰 따옴표 포함하기
# "Python is very easy." he says.
say = '"Python is very easy." he says.'
print(say)
food = "Python\'s favorite food is perl."
print(food)

## 여러 줄인 문자열을 변수에 대입하고 싶을때
# 줄을 바꾸기 위한 이스케이프 코드 \n 삽입하기.
multiline = "Life is too short\nYou need python"
print(multiline)
multiline2 = '''
Life is too short
You need Python
'''
print(multiline2)

## 문자열 곱하기
print("="*50)
print("My Program")
print("="*50)

## 문자열 길이 구하기

a = "Life is too short"
print(len(a))

## 문자열 인덱싱
a = "Life is too short, You need Python."
print(a[3]) # 문자열 a에서 4번째 자리의 문자를 의미 -> "e"
print(a[-2]) # 문자열 a에서 뒤에서 2번째 문자를 의미 -> "n"

## 문자열 슬라이싱
# 단순히 문자열에서 한 문자만을 뽑아내는 것이 아니라 'Life' 또는 'You'와 같은 단어를 뽑아내는 방법
a = "Life is too short, You need Python."
print(a[0:4]) # 문자열 a에서 0~3 인덱스를 뽑아냄 -> "Life"

## str[a:b] -> 문자열 str에서 인덱스 a<= && <b 인 문자를 슬라이싱함

print(a[19:]) # 끝 번호를 생략하면 자동적으로 문자열의 끝까지 뽑아냄
print(a[:17]) # 시작 번호를 생략하면 자동적으로 문자열의 처음부터 뽑아냄
print(a[:]) # 둘다 생략하면 전체 문자열
print(a[19:-7]) # "-" 기호 역시 사용가능함

## 문자열 바꾸기

a = "Pithon"
b = a[:1] + "y" + a[2:]
print(b) #Python

### 문자열 포매팅

## 숫자 바로 대입
print("I eat %d apples." % 3) # 정수형은 정수를 넣고싶은 자리에 %d를 넣고 삽입할 정수는 맨뒤에 %와 함께 넣는다.
print("I eat %s apples." % "five") # 문자열은 문자열을 넣고 싶은 자리에 %s
a = 3
print("I eat %d apples." % a) # 넣고 싶은 값을 나타내는 변수를 대입해도 된다.
b = "five"
print("I ate %d apples. so I was sick for %s days." % (a, b)) # 2개 이상의 값을 넣으려면 % 다음 괄호 안에 ","로 구분해서 순서대로 넣어준다.
## 그 외의 포멧 코드 종류
# %c => 문자 1개
# %f => 실수(부동소수)
# %% => 문자 "%" 자체


## 포맷 코드와 숫자 함께 사용하기

# 정렬과 공백
print("%10s" % "hi")
print("%-10sJane" % "Hi")

# 소수점 표현하기
print("%0.4f" % 3.141592) # %0.4f에서 '.'은 소수점 포인트, 그 뒤의 숫자 4는 소수점 뒤에 나올 숫자의 개수를 말한다.
# 소수점 포인트 앞의 숫자는 문자열 전체의 길이를 의미하는데,
# 숫자 0은 길이에 상관하지 않겠다는 의미이다.
print("%10.4f" % 3.141592) # 이렇게 표현하면 전체 10자리 문자열에서 오른쪽 정렬하여 표현하는 것이다.


## format 함수를 사용한 포매팅
print("I eat {0} apples.".format(3))
print("I ate {0} apples {1} days ago.".format(3, "five"))

# 숫자 값을 가진 변수로 대입하기
number = 3
print("I ate {0} apples".format(number)) # 변수도 대입가능하다

# format 정렬
print("{0:<10}".format("hi")) # 왼쪽 정렬
print("{0:>10}".format("hi")) # 오른쪽 정렬
print("{0:^10}".format("hi")) # 가운데 정렬

# format 정렬 중 공백을 문지로 채울 수 있다.
print("{0:=^10}".format("hi")) # 가운데 정렬 & 공백 "="채움
print("{0:!<10}".format("hi"))

## f 문자열 포매팅
age =26
print(f'I am {age} years old.')

