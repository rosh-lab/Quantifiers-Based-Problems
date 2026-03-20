#Program for extracting  the names from the given text..
#NamesExtractEx1.py
import re
gd="Rossum is dev of python,Gosling the dev of java,Travis is the dev of numpy and Kinney is the dev of pandas"
sp="[A-Z][a-z]+"
names=re.findall(sp,gd)
print("List of Names:")
for name in names:
    print("\t {}".format(name))