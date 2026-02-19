from textwrap import shorten

str1=input("enter string :")
str2=input("enter string :")
if len(str2)<len(str1):
    short=len(str2)
    long=len(str1)
else:
    short=len(str1)
    long=len(str2)
cnt=0
for i in range(short):
    if str1[i]==str2[i]:
        cnt+=1
print("Similar between two string is",cnt/long)