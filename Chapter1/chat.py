#WAP to print the contents of a directory using OS module.Search online for the function which does that.
#Label the program written in problem 4 with comments.

import os

#Specify the directory youu want to list.

directory_path = '/'

# directory_path = '/ yaha jis bhi file  folder ka name denge uske undar ke content ki list print kar dega'

#list all files and directories in the specified path

contents = os.listdir(directory_path)

#Print each file and directory name

for item in contents:
    print(item)

