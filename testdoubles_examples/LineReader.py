import os


def readfromfile(filename):
    if not os.path.exists(filename):
        raise Exception("File does not exist")

    infile = open(filename, "r")
    line = infile.readline()
    return line