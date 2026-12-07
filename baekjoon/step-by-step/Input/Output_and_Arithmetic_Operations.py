# ## 1. 2557 Hello World
# # Hello World!를 출력하시오.
# print("#"*5+" 1")
# print("Hello World!")

# ## 2. 1000 A+B
# # 두 정수 A와 B를 입력받은 다음, A+B를 출력하는 프로그램을 작성하시오.
# print("#"*5+" 2")
# a,b = map(int, input().split())
# print(a+b)

# ## 3. 1001 A-B
# # 두 정수 A와 B를 입력받은 다음, A-B를 출력하는 프로그램을 작성하시오.
# print("#"*5+" 3")
# a, b = map(int, input().split())
# print(a-b)

# ## 4. 10998 AxB
# # 두 정수 A와 B를 입력받은 다음, AxB를 출력하는 프로그램을 작성하시오.
# print("#"*5+" 4")
# a, b = map(int, input().split())
# print(a*b)

# ## 5. 1008 A/B
# # 두 정수 A와 B를 입력받은 다음, A/B를 출력하는 프로그램을 작성하시오.
# print("#"*5+" 5")
# a, b = map(int, input().split())
# print(a/b)

# ## 6. 10869 사칙연산
# # 두 자연수 A와 B가 주어진다. 이때, A+B, A-B, A*B, A/B(몫), A%B(나머지)ㅡ를 출력하는 프로그램을 작성하시오.
# print("#"*5+" 6")
# a,b = map(int, input().split())
# print(a+b)
# print(a-b)
# print(a*b)
# print(a//b)
# print(a%b)

# ## 7. 10926 ??!
# # 준하는 사이트에 회원가입을 하다가 joonas라는 아이디가 이미 존재하는 것을 보고 놀랐다. 
# # 준하는 놀람을 ??!로 표현한다. 준하가 가입하려고 하는 사이트에 이미 존재하는 아이디가 
# # 주어졌을 때, 놀람을 표현하는 프로그램을 작성하시오.
# print("#"*5+" 7")
# a = input()
# print(a+"??!")

# ## 8. 18108	1998년생인 내가 태국에서는 2541년생?!		
# # ICPC Bangkok Regional에 참가하기 위해 수완나품 국제공항에 막 도착한 
# # 팀 레드시프트 일행은 눈을 믿을 수 없었다. 공항의 대형 스크린에 올해가 
# # 2562년이라고 적혀 있던 것이었다. 불교 국가인 태국은 불멸기원(佛滅紀元), 
# # 즉 석가모니가 열반한 해를 기준으로 연도를 세는 불기를 사용한다. 반면, 우리나라는 
# # 서기 연도를 사용하고 있다. 불기 연도가 주어질 때 이를 서기 연도로 바꿔 주는 
# # 프로그램을 작성하시오.
# y = int(input())
# print(y-(2541-1998))

# ## 9. 10430	나머지
# A, B, C = map(int, input().split())
# print((A+B)%C)
# print(((A%C) + (B%C))%C)
# print((A*B)%C)
# print(((A%C) * (B%C))%C)

# ## 10. 2588 곱셈
# a = int(input())
# b,c,d = map(int, input())
# print(a*d)
# print(a*c)
# print(a*b)
# print(a*d+a*c*10+a*b*100)

# ## 11. 11382 꼬마 정민
# a, b, c = map(int, input().split())
# print(a+b+c)

# ## 12. 10171 고양이
# print('''\\    /\\
#  )  ( ')
# (  /  )
#  \\(__)|''')

# ## 13. 10172 개
# print('''|\\_/|
# |q p|   /}
# ( 0 )"""\\
# |"^"`    |
# ||_/=\\\\__|''')