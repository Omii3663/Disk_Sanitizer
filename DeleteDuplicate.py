import hashlib
import os
import time

# Assuming Automated_Mail handles the reporting structure
from Automated_Mail import SendMail


def CalculateCheckSum(FileName):
    hobj = hashlib.md5()
    # Safely handle file reading with 'with' block
    with open(FileName, "rb") as fobj:
        Buffer = fobj.read(1024)
        while len(Buffer) > 0:
            hobj.update(Buffer)
            Buffer = fobj.read(1024)
    return hobj.hexdigest()


def LogFileCreation(
    Totalfiles,
    DuplicateFiles,
    DeletedFiles,
    ListDuplicateChecksum,
    CompleteTime,
):
    timeStamp = time.strftime("%d-%m-%y ,%H:%M:%S")
    border = "-" * 40

    with open("LogActivity.txt", "a+") as fobj:
        fobj.write(f"{border}\n")
        fobj.write(f"Total File Count is {Totalfiles}\n")
        fobj.write(f"Duplicate File Count: {DuplicateFiles}\n")
        fobj.write(f"Deleted File Count is: {DeletedFiles}\n")
        fobj.write("Duplicate CheckSums are: ")

        for i in ListDuplicateChecksum:
            fobj.write(i + ", ")
        fobj.write("\n")

        fobj.write(f"Total Time Taken is: {CompleteTime:.4f} Seconds\n")
        fobj.write(f"Created At: {timeStamp}\n\n")

    # Send the automated email report
    SendMail(
        Totalfiles,
        DuplicateFiles,
        DeletedFiles,
        ListDuplicateChecksum,
        CompleteTime,
    )


def CleanFiles(Data):
    DuplicateFiles = 0
    DeletedFiles = 0
    ListDuplicateChecksum = []

    for ChkSum, files in Data.items():
        if len(files) > 1:
            ListDuplicateChecksum.append(str(ChkSum))
            # Total duplicate files in this group is the length of the list
            DuplicateFiles += len(files)

            # Keep the first file (index 0), delete the rest
            for fname in files[1:]:
                try:
                    os.remove(fname)
                    DeletedFiles += 1
                    print(f"🗑️ Deleted: {fname}")
                except Exception as e:
                    print(f"❌ Could not delete {fname}: {e}")

    return ListDuplicateChecksum, DeletedFiles, DuplicateFiles


def DeleteDuplicateFiles(DirectoryName):
    Data = {}
    count = 0
    start_time = time.perf_counter()

    if os.path.exists(DirectoryName):
        if os.path.isdir(DirectoryName):
            for Folder, SubFolder, File in os.walk(DirectoryName):
                for f in File:
                    filePath = os.path.join(Folder, f)
                    try:
                        ChkSumX = CalculateCheckSum(filePath)
                        if ChkSumX in Data:
                            Data[ChkSumX].append(filePath)
                        else:
                            # Fixed: Store as a list to allow .append() later
                            Data[ChkSumX] = [filePath]
                        count += 1
                    except Exception as e:
                        print(f"Skipping file {filePath} due to error: {e}")

            # Process and delete duplicates safely
            (
                ListDuplicateChecksumX,
                DeletedFilesX,
                DuplicateFilesX,
            ) = CleanFiles(Data)

            end_time = time.perf_counter()
            complete_time = end_time - start_time
            print(f"Execution took: {complete_time:.2f} seconds")

            LogFileCreation(
                Totalfiles=count,
                DeletedFiles=DeletedFilesX,
                ListDuplicateChecksum=ListDuplicateChecksumX,
                DuplicateFiles=DuplicateFilesX,
                CompleteTime=complete_time,
            )
        else:
            print("This is not a Directory")
    else:
        print("Cannot Find the Directory")
