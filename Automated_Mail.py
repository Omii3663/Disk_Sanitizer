import smtplib
import os
import datetime
from email.message import EmailMessage
from dotenv import load_dotenv
import sys

load_dotenv()


def SendMail(Totalfiles,DuplicateFiles,DeletedFiles,ListDuplicateChecksum,CompleteTime):

    # timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    print(sys.argv[3])
    sendermail = sys.argv[3]

    #app password
    app_password=os.getenv("Sender_Password")

    receiver_mail = ["kolteomkar2003@gmail.com",'ashwinikolte009@gmail.com']

    subject = ("Duplicate File Remover Report ")

    body = f"""Hello Omkar,
    The Duplicate File Removal is Sucessfully Done .

    Total Number of Files :{Totalfiles}
    Total Number of Duplicate Files :{DuplicateFiles}
    Total Number of DeleteFile Count :{DeletedFiles}
    Number of CheckSumList :{ListDuplicateChecksum}

    Total Time required:{CompleteTime}


    Please find Detailed log file Attached to this email


    Thank you
    Regards,
    Omkar Kolte
    """

    msg = EmailMessage()
    msg["from"] = sendermail
    msg["To"] = ",".join(receiver_mail)
    msg["Subject"] = subject

    msg.set_content(body)
    smtp = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    fobj = open("LogActivity.txt","rb")
    fileData = fobj.read()
    fobj.close()

    msg.add_attachment(
        fileData,
        maintype = "text",
        subtype = "plain",
        filename = "Log.txt"
    )

    try:
        #login using gmail+App Password

        smtp.login(sendermail,app_password)

        smtp.send_message(msg)
        print("Mail Send Succesfully !!... ")

    except Exception as e:
        print("Error Ocurred :",e)

    finally:
        smtp.quit()
