##Program for extracting Names and marks from the given text..
#NamesMarksExtractEx1.py
import re
gd="Rossum got 66 marks,Gosling got 34 marks,Travis got 68 marks and Kinney got 88 marks and Kinley got 11 marks and Ricche got 77 marks"
msp=r"\d{2}"
nsp="[A-Z][a-z]+"
nameslist=re.findall(nsp,gd)
markslist=re.findall(msp,gd)
print("*"*50)
print("\t Names \t\t Marks")
print("*"*50)
for names,marks in zip(nameslist,markslist):
    print("\t {} \t {}".format(names,marks))
print("*"*50)