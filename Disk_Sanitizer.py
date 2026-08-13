

import sys
import time
from DeleteDuplicate import DeleteDuplicateFiles
import schedule



def main():
    if(len(sys.argv)==4):
        # DeleteDuplicate(sys.argv[2])
        schedule.every(int(sys.argv[1])).seconds.do(DeleteDuplicateFiles,DirectoryName=sys.argv[2])
        while True:
            schedule.run_pending()
            time.sleep(1)

    elif(len(sys.argv)==2):
        if(sys.argv[1]=="--h" or sys.argv[1]=="--H"):
            print("This Disk Sanitizer Tool for removal of the Duplicate File")
            print("This Tool will Delete all Duplicate File in Commanded Driectory")
            print("Please type command --u or Usage of the Tool ")

        elif(sys.argv[1]=="--u" or sys.argv[1]=="--U"):
            print("This Tool is used Removal Duplicate with interval of time in Hours")
            print("Eg->  python fileName TimeInterval DriectoryName")
        else:
            print("Invalid Arugment  Please  type --h  for help or --u for Usage")
    else:
        print("Invaild Aurgument Please  type --u for Usage ")

    
        



    
if __name__=="__main__":
    main()