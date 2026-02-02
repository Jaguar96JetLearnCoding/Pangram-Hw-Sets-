sentence=input(str("Enter a sentence: "))
sentence=sentence.lower()
alphabet_set=set("abcdefghijklmnopqrstuvwxyz")
sentence_set=set(sentence)
if alphabet_set.issubset(sentence_set):
    print("The sentence is a pangram")
else:
    print("The sentence is not a pangram")

 

