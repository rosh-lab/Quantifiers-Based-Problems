##Program for extracting Names and marks from the given file(Student.data)
#NamesMarksExtractEx2.py
import re
try:
    with open("C:\\Users\\rosha\\Downloads\\Student.data","r") as fp:
        filedata=fp.read()
        nameslist=re.findall(r"[A-Z][a-z]+",filedata)
        markslist=re.findall(r"\d{2}",filedata)
        print("*" * 50)
        print("\t Names \t\t Marks")
        print("*" * 50)
        for names, marks in zip(nameslist, markslist):
            print("\t {} \t {}".format(names, marks))
        print("*" * 50)
except FileNotFoundError:
    print("File does not exist")