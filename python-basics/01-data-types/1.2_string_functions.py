### 문자열 관련 함수들

## 문자 개수 세기 - count()
a = "seungwoo"
answer = a.count("o")
print(answer)

## 위치 알려주기 1 - find
a = "Python is the best choice"
print(a.find("b")) # a 문자열에서 문자 "b"가 처음 나온 위치
print(a.find("k")) # a 문자열에 해당 문자가 없으면 -1 반환

## 위치 알려주기 2 - index
print(a.index("b")) # 기본적으로 find 함수와 같음
# print(a.index("k")) # find 함수와는 다르게 문자가 문자열에 존재하지 않으면 오류발생

## 문자열 삽입 - join
print(",".join('abcd')) # 문자열의 각각 문자 사이에 ','를 삽입했다.
# 리스트나 튜플도 문자를 삽입해 문자열로 반환시켜 사용할 수 있다.
print(",".join(['a','b','c','d']))

## 소문자/대문자 바꾸기 - upper/lower
a = "happy"
print(a.upper())
print(a.lower())

## 오른쪽/왼쪽 공백 지우기 - lstrip/rstrip 
a = "   hi   "
print(a.lstrip()) # 왼쪽 공백 지우기
print(a.rstrip()) # 오른쪽 공백 지우기

## 문자열 바꾸기 - replace
a = "Life is too short"
print(a.replace("Life", "Your leg")) # replace(a, b) a 문자열을 b로 바꾼다.

## 문자열 나누기 - split
print(a.split()) # 공백을 기준으로 문자열 나눔 -> 리스트로 반환
b = "a:b:c:d"
print(b.split(":")) # 특정문자를 기준으로 문자열을 나눌 수 있다.