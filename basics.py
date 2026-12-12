#1.variables hold values
college="sample college"
year=3
print("College:",college)
print("Year:",year)

#2.if chhoces what to do
attendance=72
if attendance>=75:
    print("You can write the exam")
else:
    print("Attendance is low:",attendance,"percent.")
    
#3. Alist holds many values:for repeats work for each one
topics=["library","exam","bus pass"]
for topic in topics:
    print("Students ask about:",topic)