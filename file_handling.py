#file handling 
# file = open('funtion.py')
# print(file.read())
# file.close()

#  w = write mode # 1 w ke pass ager file ni h to khud se create kar le ga file 2 agr user ke pass data h to usme over rite kar de ga 
#  a = append mode
#  r = read mode
#  x = create mode

# write mode
# file = open('sneha.txt','w')
# file.write('hello my name is sneha')

# append mode
# file = open('sneha.txt','a')
# file.write('hello my name is sneha how are you a(append)')
# file.close

# file = open("sneha.txt","r")
# for i in file:
#     print(i)
# file.close
 
#with statement (ye auto close kar deta h)
# read
# with open("sneha.txt","r") as file:
#     print(file.read())
# write
# with open('sneha.txt','w') as file:
#     file.write('content overwritten')
#     print('done')

# path
# # C:\Users\Lenovo\Desktop\New folder\sneha.txt
# from pathlib import Path
# p = Path('sneha.txt')
# if p.exists():
#     print("file exists")
# else:
#     print("file does not exists")

# file me ham (read , write ,apend, create) kar sakte h 
# or folder me bas 2 cheja kar sakte h ()

# pk ui banane ke liay use karete h 

