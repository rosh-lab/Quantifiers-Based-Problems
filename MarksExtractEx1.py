##Program for extracting  the marks from the given text..
#MarksExtractEx1.py
import re
gd="Rossum got 66 marks,Gosling got 34 marks,Travis got 68 marks and Kinney got 88 marks and Kvr got 11 marks"
sp=r"\d{2}"
markslist=re.findall(sp,gd)
for marks in markslist:
    print("\t {}".format(marks))