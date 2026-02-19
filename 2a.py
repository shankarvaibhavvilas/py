sentence=input("enter the sentence:")
words=digits=upper=lower=0
split_sent=sentence.split( )
print("the result of split of input sentence is:\n"+str(split_sent)+"\n")
words=len(split_sent)
for c in sentence:
    if c.isdigit():
        digits=digits+1
    elif c.isupper():
        upper=upper+1
    elif c.islower():
        lower=lower+1
print("no of words",words)
print("no of digits",digits)
print("no of lowercase",lower)
print("no of uppercase",upper)
