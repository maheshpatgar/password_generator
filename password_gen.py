import string
import random

def gen():
      s1=string.ascii_uppercase
      s2=string.ascii_lowercase
      s3=string.digits
      s4=string.punctuation
      s5=string.octdigits
      passlen=int(input("enter the password length\n"))

      s=[]
      s.extend(list('s1'))
      s.extend(list('s2'))
      s.extend(list('s3'))
      s.extend(list('s4'))
      s.extend(list('s5'))
      #print(s)
      random.shuffle(s)
      pas=("".join(s[0:passlen]))
      print(pas)
gen()