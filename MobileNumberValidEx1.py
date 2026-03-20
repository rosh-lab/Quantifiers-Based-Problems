#Program for Validating Mobile Number by using Regular Expressions..
#MobileNumberValidEx1.py
import re
while(True):
    mno=input("Enter Ur Mobile Number:")
    if(len(mno)==10):
        res=re.search(r"\d{10}",mno) #Heer r is raw data neglect warning
        if(res!=None):
            print("\t {} is valid Mobile Number-Save".format(mno))
            break
        else:
            print("\t {} is Invalid Mobile Number-bcoz it contains non ints--try again".format(mno))
    else:
        print("\t {} is Invalid Mobile Number due to its length--try again".format(mno))
