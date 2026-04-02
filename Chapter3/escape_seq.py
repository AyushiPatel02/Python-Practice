#"Jack is a good boy but not a bad boy" isko agar but not a bad boy ko alag line me likhna chaahe to direct nhi break kar sakte iske liye escape sequence ka use karna padega.
# escape sequence ka use karne ke liye \n ka use karte hai. iska matlb jaha s bhi \n milega waha se string break ho jayegi. new wali line me. jaha jaha bhi  \n lagega waha se break hogi line.
# there are multiple ltypes of escape sequence like \n, \t, \b, \r, \f, \', \", \\, \ooo, \xhh
# \n – New Line
# \t – Horizontal Tab
# \b – Backspace
# \r – Carriage Return
# \f – Form Feed
# \' – Single Quote same as double
# \" – Double Quote  for example ham chahte ki koi bhi word double quote me aa jae to agar normally string likhte time laga denge to  error ayegi iske  liye  \" ka use karte hai.ex-:"Jack is a good boy\nbut not a bad \"boy\"".
# \\ – Backslash
# \ooo – Octal value
# \xhh – Hex value
a= "Jack is a good boy\nbut not a bad boy"
print(a)