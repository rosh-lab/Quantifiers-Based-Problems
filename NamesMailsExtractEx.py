#Program for Extracting names and mails from the given file(mails.info)
#NamesMailsExtractEx.py
import re
try:
    with open("C:\\Users\\rosha\\Downloads\\mails.info","r") as fp:
        filedata=fp.read()
        nameslist=re.findall(r"[A-Z][a-z]+",filedata)
        mailslist=re.findall(r"\S+@\S+",filedata)
        print("*" * 50)
        print("\t Names \t\t Mails")
        print("*" * 50)
        for names, mails in zip(nameslist, mailslist):
            print("\t {} \t {}".format(names, mails))
        print("*" * 50)
except FileNotFoundError:
    print("File does  not exist")