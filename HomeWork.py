from math import log

#recuperation des probabilités des symboles d'une source
def getSrc():
    src=[]
    try:
        x = int(input("combien de symboles dans la source:"))#nombre de symboles dans la source 
    except ValueError:
        print("entrer un nombre ENTIER")
        return getSrc()#recall de la fonction en cas d'erreur(boucle infinie jusqu'a ce que l'utilisateur entre une valeur correcte)
    if x <= 0:
        print("le nombre de symboles doit être positif")
        return getSrc()
    for i in range(x):
        p = eval(input("entrer la probabilité X"+str(i+1)+":"))
        src.append(p)
  
    if sum(src) != 1.0:#la somme des probabilités doit être égale à 1
        print("cette source n'est pas valide, la somme des probabilités doit être égale à 1\nReentrer")
        return getSrc()
    return src

#1.
#calcule du quantité d'information d'un symbole
def calcQinfo(p):
  
    return  log(1/p, 2)
#affichage du quantité d'information de chaque symbole
def QinfoDesSymboles(src):
    i=1
    for p in src:
        print("la quantité d'info de",i,"symbole :", calcQinfo(p),"bit")
        i+=1

    return
#calcule de l'entropie de la source
def calcEntopy(src) :
    entropy = 0
    for p in src:
        entropy += p * log(1/p, 2)

    return entropy
#menu de traitement pour une source
def traitementUneSource():
    src = getSrc()
    while True:
        choix = input("1-calculer la quantité d'info des symboles\n2-calculer l'entropie de la source \n 0-retourner\n")
        if choix == '1':
            QinfoDesSymboles(src)
        elif choix == '2':
            entropie = calcEntopy(src)
            print("l'entropie de la source est:", entropie,"bit/symbole")
        elif choix == '0':
            return
        else:
            print("choix invalide! Reentrer")

#2.
#recuperation des deux sources
def getDeuxSrc(independance):
    print("Source X:")
    src1 = getSrc() 
    if independance.lower() == 'oui':#en cas d'indépendance des sources en recupérant les proba des symboles du 2ème source normalement
        print("Source Y:")
        src2 = getSrc()
        return src1, src2
    choix = input("entrer les probabilités conditionnelles:\n1-P(Xi|YJ) \n2-P(Yj|Xi)")#si non on demande les proba conditionnelles
    x = getProbaConditionnelle(src1,choix)
    probaConditionnelle = x[0]
    choix = x[1]
    return src1, probaConditionnelle, choix #le variables choix permet de savoir quel type de proba conditionnelles a été entré par l'utilisateur

#recuperation des probabilités conditionnelles entre deux sources
def getProbaConditionnelle(src1,choix):
    try:
        nS = int(input("combient de symbole dans la source Y ?"))
    except ValueError:
        print("entrer un nombre ENTIER")
        return getProbaConditionnelle(src1,choix) #recall de la fonction en cas d'erreur(boucle infinie jusqu'a ce que l'utilisateur entre une valeur correcte)
    probaConditionnelle = []
    for i in range(len(src1)):
        row = []
        for j in range(nS):
            if choix == '2':    #P(Yj|Xi)
                p = eval(input("entrer la probabilité P(Y" + str(j+1) + "|X" + str(i+1) + "):"))
            else:             #P(Xi|Yj)
                p = eval(input("entrer la probabilité P(X" + str(j+1) + "|Y" + str(i+1) + "):"))    
            row.append(p)
        if sum(row) != 1.0:
            print("la somme des probabilités conditionnelles doit être égale à 1")
            return getProbaConditionnelle(src1, choix)
        probaConditionnelle.append(row)
    return probaConditionnelle, choix


#calcule des probabilités conjointes entre deux sources
def calcProbaConjointe(p1,p2,independance):
    probaConjointe = []
    if independance.lower() == 'oui':
        for xi in p1:
            row = []
            for yj in p2:
                pCon= xi * yj
                row.append(pCon)
            probaConjointe.append(row)  
    elif independance.lower() == 'non':
        for i in range(len(p1)):
            row = []
            for j in range(len(p2[i])):
                pCon = p1[i] * p2[i][j]
                row.append(pCon)
            probaConjointe.append(row)     
    return probaConjointe

#calcule des probabilités de la 2ème source à partir des probabilités conjointes
def calcProbaSrc2(probaConjointe):
    probaSrc2 = []
    for j in range(len(probaConjointe[0])):
        pYj = 0
        for i in range(len(probaConjointe)):
            pYj += probaConjointe[i][j]
        probaSrc2.append(pYj)
    return probaSrc2

#calcule des probabilités conditionnelles à partir des probabilités conjointes P(X|Y)=P(X,Y)/P(Y) ou P(Y|X)=P(X,Y)/P(X)
def calcProbaCond(src, probaConjointe):
    probaConditionnelle = []
    for i in range(len(probaConjointe)):
        row = []
        for j in range(len(probaConjointe[i])):
            pCond = probaConjointe[i][j] / src[j]
            row.append(pCond)
        probaConditionnelle.append(row)
    return probaConditionnelle

#le paramètre caller permet de savoir si la fonction est appelée à partir du menu principal (caller=0) ou en interne (caller=1)

#calcule de l'entropie conjointe entre deux sources
def calcEntropyConjointe(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, caller):
    entropy = 0
    if caller == 0: #en cas d'appel a partir du menu de traitement de deux sources l'utilisateur peut choisir la lois a utiliser 
        choix = input("utiliser :\n 1-Σ P(X,Y)=P(xi,yj).log²(1/P(Xi,Yj)) \n2-P(X,Y)=H(X)+H(Y|X)|H(Y)+H(X|Y)\n 3-P(X,Y)=H(X)+H(Y)-I(X,Y)\n ")
    else:
        choix = '1'#en cas d'appel interne on utilise la premiere formule par defaut pour eviter les appels circulaires
    if choix == '1':#loi 1
        for row in probaConjointe:
            for p in row:
                entropy += p * log(1/p, 2)
    elif choix == '2':#loi 2
        c=input("1-H(X,Y)=H(X)+H(Y|X) \n2-H(X,Y)=H(Y)+H(X|Y) \n")
        if c=='2':
            ent=calcEntopy(src2)
        else:
            ent=calcEntopy(src1)    
        entropy = ent + calcEntropieConditionnelleMoyenne(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, 1)
 
    elif choix == '3':#loi 3
        entropy = calcEntopy(src1) + calcEntopy(src2) - calcInformationMutuelle(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, 1)   
    return entropy

#calcule de l'entropie conditionnelle moyenne entre deux sources
def calcEntropieConditionnelleMoyenne(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, caller):
    entropieConditionnelle = 0
    while True:
        c=input("calcule de \n1-H(X|Y) \n2-H(Y|X) \n")
        if c in ['1','2']:
            break
        else:
            print("choix invalide! Reentrer")

    if independance.lower() == 'oui':
        if c=='2':
            print("les sources sont indépendantes donc H(Y|X)=H(Y)")
            entropieConditionnelle = calcEntopy(src2)
        else:
            print("les sources sont indépendantes donc H(X|Y)=H(X)")
            entropieConditionnelle = calcEntopy(src1)
    elif independance.lower() == 'non':
        if caller == 0:
            choix = input("utiliser :\n 1-H(X|Y)= Σ P(X,Y).log²(1/P(X|Y))|H(Y|X)= Σ P(X,Y).log²(1/P(Y|X)) \n2-H(X|Y)=H(X,Y)-H(Y)|H(Y|X)=H(X,Y)-H(X)\n3-H(X|Y)=H(X)-I(X,Y)|H(Y|X)=H(Y)-I(X,Y)\n ")
        else:
            choix = '1'
        if choix == '1': #loi 1
            for i in range(len(probaConjointe)):
                for j in range(len(probaConjointe[i])):
                    if c=='1':
                        entropieConditionnelle += probaConjointe[i][j] * log(1/(probaCondXY[i][j]), 2) 
                    else:
                        entropieConditionnelle += probaConjointe[i][j] * log(1/(probaCondYX[i][j]), 2) 
        elif choix == '2':#loi 2
            if c=='1':    
                entropieConditionnelle = calcEntropyConjointe(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, 1) - calcEntopy(src2)
            else:
                entropieConditionnelle = calcEntropyConjointe(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, 1) - calcEntopy(src1)
        elif choix == '3':#loi 3
            if c=='1':
                entropieConditionnelle = calcEntopy(src1) - calcInformationMutuelle(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, 1)
            else:
                entropieConditionnelle = calcEntopy(src2) - calcInformationMutuelle(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, 1)
        else:
            print("choix invalide! Reentrer")
    return entropieConditionnelle        

def calcInformationMutuelle(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, caller):
    infoMutuelle = 0
    if independance.lower() == 'oui':
        print("les sources sont indépendantes donc I(X,Y)=0")
    elif independance.lower() == 'non':   
        if caller == 0:
            choix = input("utiliser :\n 1-I(X,Y)= Σ P(X,Y).log²(P(X,Y)/(P(X).P(Y))) \n2-I(X,Y)=H(X)-H(X|Y)|H(Y)-H(Y|X)\n3-I(X,Y)=H(X)+H(Y)-H(X,Y)\n ")
        else:
            choix = '1'
        if choix == '1': #loi 1
            for i in range(len(probaConjointe)):
                for j in range(len(probaConjointe[i])):
                    pXY = probaConjointe[i][j]
                    pX = src1[i]
                    pY = src2[j]
                    infoMutuelle += pXY * log(pXY / (pX * pY), 2)
        elif choix == '2':#loi 2
           c=input("1-I(X,Y)=H(X)-H(X|Y) \n2-I(X,Y)=H(Y)-H(Y|X) \n")
           if c=='2':
               ent=calcEntopy(src2)
           else:
               ent=calcEntopy(src1)
           infoMutuelle = ent - calcEntropieConditionnelleMoyenne(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, 1)
        elif choix == '3':#loi 3
            infoMutuelle = calcEntopy(src1) + calcEntopy(src2) - calcEntropyConjointe(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, 1)
        else:
            print("choix invalide! Reentrer")
    return infoMutuelle                

#menu de traitement pour deux sources
def traitementDeuxSources(sources,independance):

    if(sources is None):
        print("sont t'elles indépendantes ?")
        while True:
            independance = input()
            if independance.lower() in ['oui', 'non']:
                break
            print("Veuillez entrer 'oui' ou 'non'.")
        sources = getDeuxSrc(independance)
        print(sources)
    #calcule des données necessaires
    src1 = sources[0]   #affectation des proba de la 1ère source
    if independance.lower() == 'oui':#en cas d'indépendance des sources
        src2 = sources[1] #affectation des proba de la 1ère source
        probaConjointe = calcProbaConjointe(src1, src2, independance)#calcule des proba conjointes
        probaCondXY = None
        probaCondYX = None
    else:    
        probaConjointe = calcProbaConjointe(src1, sources[1], independance)
        src2 = calcProbaSrc2(probaConjointe)#calcule des proba de la 2ème source
        if sources[2]== '1':#si l'utilisateur a entré P(Xi|Yj)
            probaCondXY = sources[1]
            probaCondYX = calcProbaCond(src1, probaConjointe)
        else:  #si l'utilisateur a entré P(Yj|Xi)
            probaCondYX = sources[1]
            probaCondXY = calcProbaCond(src2, probaConjointe)
    choix = input("calcule : \n 1-entropie conjointe \n2-entropie conditionnelle moyenne \n3-information multuelle\n0-retourner\n")
    if choix == '1':    
        entropy = calcEntropyConjointe(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, 0)
        print("L'entropie conjointe est:", entropy, "bit/symbole")   
    elif choix == '2':         
        entropieCon = calcEntropieConditionnelleMoyenne(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, 0)
        print("L'entropie conditionnelle moyenne est:", entropieCon, "bit/symbole")
    elif choix == '3':
        infoMutuelle = calcInformationMutuelle(src1, src2, probaConjointe, probaCondXY, probaCondYX, independance, 0)
        print("L'information mutuelle est:", infoMutuelle, "bit")
    elif choix == '0':
        return
    else:
        print("choix invalide! Reentrer")
    return traitementDeuxSources(sources,independance)    

#menu principal 
def main():
    while True:
        choix = input("1-une source \n2-deux sources \n 0-exit\n")
        if choix == '1':
            traitementUneSource()
        elif choix == '2':
            traitementDeuxSources(None, None)
        elif choix == '0':    
            return
        else:
            print("choix invalide! Reentrer")

#execution du menu principal
if __name__ == "__main__":
    main()