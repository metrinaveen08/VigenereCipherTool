print('''  ██╗   ██╗██╗ ██████╗ ███████╗███╗   ██╗██████╗ ███████╗    
    ██║   ██║██║██╔════╝ ██╔════╝████╗  ██║██╔══██╗██╔════╝    
    ██║   ██║██║██║  ███╗█████╗  ██╔██╗ ██║██████╔╝█████╗      
    ╚██╗ ██╔╝██║██║   ██║██╔══╝  ██║╚██╗██║██╔══██╗██╔══╝      
     ╚████╔╝ ██║╚██████╔╝███████╗██║ ╚████║██║  ██║███████╗    
      ╚═══╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝    
     ██████╗██╗██████╗ ██╗  ██╗███████╗██████╗                 
    ██╔════╝██║██╔══██╗██║  ██║██╔════╝██╔══██╗                
    ██║     ██║██████╔╝███████║█████╗  ██████╔╝                
    ██║     ██║██╔═══╝ ██╔══██║██╔══╝  ██╔══██╗                
    ╚██████╗██║██║     ██║  ██║███████╗██║  ██║                
     ╚═════╝╚═╝╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝                
                                                               ''')



alphabet="abcdefghijklmnopqrstuvwxyz"
cipherx={}
i =0
while i<26:
    j = alphabet[i]
    cipherx[j]=i
    i+=1

plainText=str(input("plain text: "))
key=str(input("key: "))
keyint=[]
i=0
while i<len(key):
    j = key[i]
    keyint.append(cipherx[j])
    i+=1
cipherText1=[]
i=0
while i<len(plainText):
   # j = plainText[i]
    cipherText1.append((cipherx[plainText[i]]+keyint[i%len(key)])%26)
    i+=1
cipher=[]
i=0
while i<len(plainText):
    cipher.append(alphabet[cipherText1[i]])
    i+=1
print("Cipher Text:","".join(cipher))
    
