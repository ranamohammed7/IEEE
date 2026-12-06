def repeatLetters(word,num):
     if not isinstance(word,str) or num<1:
          return "Invalid Input"
       
     new_word=""
     for letter in word:
         new_word+=letter*num
     return new_word

print("The Test Cases are: ")
print("I"+repeatLetters("E",3))
print(repeatLetters("Hi",3))
print(repeatLetters("AB",2))
print(repeatLetters(3,2))
print(repeatLetters("AB",-1))





