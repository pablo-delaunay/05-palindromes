#### Fonction secondaire


def ispalindrome(s):
    s= s.replace("é","e")
    s= s.replace("è","e")
    s= s.replace("ê","e")
    s= s.replace("à","a")
    s= s.replace("ù","u")
    s= s.replace("û","u")
    s= s.replace("ç","c")
    s= s.replace("ô","o")
    s= s.replace("î","i")
    s= s.replace("ï","i")
    s= s.replace(" ","")
    s= s.lower()
    s= s.replace(",","")
    s= s.replace(".","")
    s= s.replace("!","")
    s= s.replace("?","")
    s= s.replace(";","")
    s= s.replace(":","")
    s= s.replace("'","")
    s= s.replace('"',"")
    s= s.replace("«","")
    s= s.replace("»","")
    s= s.replace("(","")
    s= s.replace(")","")
    s= s.replace("-","")
    s= s.replace("_","")
    s= s.replace("[","")
    s= s.replace("]","")
    s= s.replace("{","")
    s= s.replace("}","")
    s= s.replace("/","")
    s= s.replace("\\","")
    s= s.replace("@","")
    s= s.replace("#","")
    s= s.replace("$","")
    s= s.replace("%","")
    s= s.replace("^","")
    s= s.replace("&","")
    s= s.replace("*","")
    s= s.replace("+","")
    s= s.replace("=","")
    s= s.replace("<","")
    s= s.replace("É","e")
    s= s.replace("È","e")
    s= s.replace("Ê","e")
    s= s.replace("À","a")
    s= s.replace("Ù","u")
    s= s.replace("Û","u")
    s= s.replace("Ç","c")
    s= s.replace("Ô","o")
    s= s.replace("Î","i")
    s= s.replace("Ï","i")
    s= s.replace("Œ","oe")
    s= s.replace("œ","oe")
    s= s.replace("Æ","ae")
    s= s.replace("æ","ae")
    s= s.replace("0","")
    s= s.replace("1","")
    s= s.replace("2","")
    for i in range (len(s)//2):
        if s[i]!=s[-i-1]:
            return False
    print('est un palindrome')
    return True

        

    
    
    

#### Fonction principale


def main():

    # vos appels à la fonction secondaire ici

    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))


if __name__ == "__main__":
    main()