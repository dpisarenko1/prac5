n=str(input())
flag=True
if len(n)!=4:
    flag=False
if n[0]==n[1] or n[0]==n[2] or n[0]==n[3] or n[1]==n[2] or n[1]==n[3] or n[2]==n[3]:
    flag=False
else:
    flag=False
if int(n)>=1990 and int(n)<=2050:
    flag=False
if flag==True:
    print('OK')
else:
    print('ERROR')
