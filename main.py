import numpy as np
import random
from matplotlib import pyplot as plt
from IPython.display import clear_output

def generateRandomInstances(n,k):
    if not type(n) is int or not type(k) is int:
        raise TypeError("Seulement des entiers sont permis") 
    if k <= 0 or k>5:
        raise Exception("Le nombre de robots doit être un entier compris entre 1 et 5") 
    if n<8:
        raise Exception("La taille du plateau doit être supérieure ou égale à 8") 
    if n%2!=0:
        raise Exception("La taille du plateau doit être paire") 
        
    cellules = np.zeros((n,n), dtype=int)
    verticaux = np.zeros((n,n-1), dtype=int)
    horizontaux = np.zeros((n-1,n), dtype=int)
    
    #on place des murs verticaux sur la première et dernière ligne (on en place n/4 aléatoirement)
    
    nb=n//4
    
    lv=random.sample(range(0,n-1), nb)
    for i in range(nb):
        verticaux[0,lv[i]]=1
        
    lv=random.sample(range(0,n-1), nb)  
    for i in range(nb):
        verticaux[n-1,lv[i]]=1 
        
    #on place des murs horizontaux sur la première et dernière colonne (on en place n/4 aléatoirement)
    
    lv=random.sample(range(0,n-1), nb)
    for i in range(nb):
        horizontaux[lv[i],0]=1
        
    lv=random.sample(range(0,n-1), nb)
    for i in range(nb):
        horizontaux[lv[i],n-1]=1
        
    
    #on place les doubles murs. On en place 1 pour 1 sous-ensemble de carré de 4 cellules sur deux (sans compter les lignes et colonnes du bord)
        
    #on parcourt les coins supérieurs gauches de chacun des carrés de 4 cellules
    
    l = [i for i in range(1,n-2) if (i-1)%4==0]
    
    for  i in l:
        for j in l:
            choixh=random.randint(0,1)
            choixv=random.randint(0,1)
            choixa=random.randint(0,1)
            if choixa==0:
                horizontaux[i+choixv-1,j+choixh]=1
                verticaux[i+choixv,j+choixh-1]=1
            else:
                horizontaux[i+choixv,j+choixh]=1
                verticaux[i+choixv,j+choixh]=1
                    
    #on ajoute un ilot central

    horizontaux[n//2-2,n//2-1]=1
    horizontaux[n//2-2,n//2]=1
    horizontaux[n//2,n//2-1]=1
    horizontaux[n//2,n//2]=1
    verticaux[n//2-1,n//2-2]=1
    verticaux[n//2,n//2-2]=1
    verticaux[n//2-1,n//2]=1
    verticaux[n//2,n//2]=1

    #on place k robots au hasard (noté 1,2,...,k), mais pas dans l'ilot central. Le robot 1 sera le robot devant atteindre la cible but.

    for i in range(1,k+1):
        posok=False
        while not posok:
            abs=random.randint(0,n-1)
            ord=random.randint(0,n-1)
            #pas dans l'ilot central
            if not((abs==(n//2-1) and ord==(n//2-1)) or (abs==(n//2-1) and ord==(n//2)) or (abs==(n//2) and ord==(n//2-1)) or (abs==(n//2) and ord==(n//2))):
                if (cellules[abs,ord]==0):
                    cellules[abs,ord]=i
                    posok=True
        
    #choix d'une cible but

    posok=False
    it=1
    while not posok:
        butx=random.randint(1,n-2)
        buty=random.randint(1,n-2)
        #pas dans l'ilot central
        if not((butx==(n//2-1) and buty==(n//2-1)) or (butx==(n//2-1) and buty==(n//2)) or (butx==(n//2) and buty==(n//2-1)) or (butx==(n//2) and buty==(n//2))):
            if cellules[butx,buty]==0:  #un robot n'est pas sur la cible but
                #on vérifie que l'on est dans un "coin"
                if (((horizontaux[butx-1,buty]==1) or (horizontaux[butx,buty]==1)) and ((verticaux[butx,buty-1]==1) or (verticaux[butx,buty]==1))):
                    cellules[butx,buty]=-1
                    posok=True
        
    return cellules,verticaux,horizontaux


    
def showgrid(n,cellules,verticaux,horizontaux):         
    plt.grid()    

    plt.xlim([0, n])
    plt.ylim([0, n])
   
    plt.xticks(range(n+1))
    plt.yticks(range(n+1))
    ax = plt.gca()
    ax.set_aspect('equal', adjustable='box')
    
    scolor=["blue","black","green","yellow","red"]
 
    for i in range(n):
        for j in range(n):
            s=""
            if cellules[i][j]>0:
                s=s+'r'+str(cellules[i][j]) 
                plt.text(j,n-i-1,s, fontsize=220//n,color=scolor[cellules[i,j]-1])
            elif cellules[i][j]==-1:                
                plt.text(j,n-i-1,'t', fontsize=220//n,color='blue')
    
    for i in range(n):
        for j in range(n-1):
            if verticaux[i][j]==1:
                p1=[j+1,j+1]
                p2=[n-i,n-i-1]
                plt.plot(p1,p2,color='black',linewidth=3)
                
    for i in range(n-1):
        for j in range(n):
            if horizontaux[i][j]==1:
                p1=[j,j+1]
                p2=[n-i-1,n-i-1]
                plt.plot(p1,p2,color='black',linewidth=3)
                
    ax.axes.xaxis.set_ticklabels([])
    ax.axes.yaxis.set_ticklabels([])
    plt.grid(True)
                
    plt.show()
    #plt.savefig('exemple.png')


#Question 4

def rencontre_obstacle(n, x, y, xt, yt, cellules, murs, direction):
    if (xt<0 or yt<0 or xt>=n or yt>=n):
        return True
    if (cellules[xt][yt]!=0 and cellules[xt][yt]!=-1):
        return True
    if direction == "gauche":
        if murs[x][y-1]==1:
            return True
    if direction == "droite":
        if murs[x][y]==1:
            return True
    if direction == "haut":
        if murs[x-1][y]==1:
            return True
    if direction == "bas":
        if murs[x][y]==1:
            return True
    return False

def maj_pos(x, y, xt, yt, cellules):
    cellules[x][y] = 0
    cellules[xt][yt] = 1
    return cellules

def explore_gauche(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty):
    # Exploration gauche
    fait = False
    while not rencontre_obstacle(n, x, y, xt, yt-1, tmp, verticaux, "gauche") and not (x == butx and y == buty):
        print("gauche")
        
        xt = x
        yt = y-1
        #cout += 1
        #maj de la position du robot et de la matrice
        tmp = maj_pos(x, y, xt, yt, tmp)
        clear_output(wait=True)
        showgrid(n,tmp,verticaux,horizontaux)
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_bas(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty):
    # Exploration bas
    fait = False
    while not rencontre_obstacle(n,  x, y, xt+1, yt, tmp, horizontaux, "bas") and not (x == butx and y == buty):
        print("bas")
        
        xt = x+1
        yt = y
        #cout += 1
        #maj de la position du robot et de la matrice
        tmp = maj_pos(x, y, xt, yt, tmp)
        clear_output(wait=True)
        showgrid(n,tmp,verticaux,horizontaux)
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_droite(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty):
    # Exploration droite
    fait = False
    while not rencontre_obstacle(n,  x, y, xt, yt+1, tmp, verticaux, "droite") and not (x == butx and y == buty):
        print("droite")
        
        xt = x
        yt = y+1
        #cout += 1
        #maj de la position du robot et de la matrice
        tmp = maj_pos(x, y, xt, yt, tmp)
        clear_output(wait=True)
        showgrid(n,tmp,verticaux,horizontaux)
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_haut(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty):
    # Exploration haut
    fait = False
    while not rencontre_obstacle(n,  x, y, xt-1, yt, tmp, horizontaux, "haut") and not (x == butx and y == buty):
        print("haut")
        
        xt = x-1
        yt = y
        #cout += 1
        #maj de la position du robot et de la matrice
        tmp = maj_pos(x, y, xt, yt, tmp)
        clear_output(wait=True)
        showgrid(n,tmp,verticaux,horizontaux)
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait
        

def recherche_brut(m , cellules,verticaux,horizontaux):
    countp = 0
    axe = "H"
    # Order of priority for each function
    priority_orderH = ["gauche", "droite"]
    priority_orderV = ["haut", "bas"]
    while countp<m:
        n = len(cellules)
        but = np.where(cellules==-1)
        # coordonnées de la cible
        butx = but[0][0]
        buty = but[1][0]
        depart = np.where(cellules == 1)
        # coordonnées de départ
        x = depart[0][0]
        y = depart[1][0]
        xt = x
        yt = y
        cout = 0
        tmp = np.copy(cellules)
        
        circuit = []
        axeP = "H"
        while (cout<m):
            pos = []
            if axeP == "H":
                if priority_orderH[0] == "gauche":
                    x, y, fait = explore_gauche(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                    xt = x
                    yt = y
                    if not fait:
                        priority_orderH.pop(0)
                        priority_orderH.append("gauche")
                    else:
                        pos.append((x, y))
                        cout += 1
                else:
                    x, y, fait = explore_droite(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                    xt = x
                    yt = y
                    if not fait:
                        priority_orderH.pop(0)
                        priority_orderH.append("droite")
                    else:
                        pos.append((x, y))
                        cout += 1
                    #pos.append((x, y))
                    
                if priority_orderV[0] == "bas":
                    x, y, fait = explore_bas(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                    xt = x
                    yt = y
                    if not fait:
                        priority_orderV.pop(0)
                        priority_orderV.append("bas")
                    else:
                        pos.append((x, y))
                        cout += 1
                    #pos.append((x, y))
                
                else:
                    x, y, fait = explore_haut(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                    xt = x
                    yt = y
                    if not fait:
                        priority_orderV.pop(0)
                        priority_orderV.append("haut")
                    else:
                        pos.append((x, y))
                        cout += 1
                    #pos.append((x, y))
            else:
                if priority_orderV[0] == "bas":
                    x, y, fait = explore_bas(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                    xt = x
                    yt = y
                    if not fait:
                        priority_orderV.pop(0)
                        priority_orderV.append("bas")
                    else:
                        pos.append((x, y))
                        cout += 1
                    #pos.append((x, y))
                else:
                    x, y, fait = explore_haut(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                    xt = x
                    yt = y
                    if not fait:
                        priority_orderV.pop(0)
                        priority_orderV.append("haut")
                    else:
                        pos.append((x, y))
                        cout += 1
                    #pos.append((x, y))
                if priority_orderH[0] == "gauche":
                    x, y, fait = explore_gauche(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                    xt = x
                    yt = y
                    if not fait:
                        priority_orderH.pop(0)
                        priority_orderH.append("gauche")
                    else:
                        pos.append((x, y))
                        cout += 1
                    #pos.append((x, y))
                else:
                    x, y, fait = explore_droite(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                    xt = x
                    yt = y
                    if not fait:
                        priority_orderH.pop(0)
                        priority_orderH.append("droite")
                    else:
                        pos.append((x, y))
                        cout += 1
                    #pos.append((x, y))
            #cout += 2
            if (x == butx and y == buty):
                print("Trouvé")
                return True, cout, tmp
            if pos in circuit:
                print("Boucle")
                if axe == "H":
                    first = priority_orderH.pop(0)
                    priority_orderH.append(first)
                    axe = "V"
                else:
                    first = priority_orderV.pop(0)
                    priority_orderV.append(first)
                    axe = "H"
                circuit = []
                #return False, cout, tmp
            circuit.append(pos)
            
        
        if axe == "H":
            first = priority_orderH.pop(0)
            priority_orderH.append(first)
            axe = "V"
        else:
            first = priority_orderV.pop(0)
            priority_orderV.append(first)
            axe = "H"
        
        countp += 1
        if countp % 4 == 0:
            if axeP == "H":
                axeP = "V"
            else:
                axeP = "H"
            
    return False, cout, tmp
    
    
def recherche_arborescente(m, cellules, verticaux, horizontaux):
    n = len(cellules)
    but = np.where(cellules==-1)
    # coordonnées de la cible
    butx = but[0][0]
    buty = but[1][0]
    depart = np.where(cellules == 1)
    # coordonnées de départ
    x = depart[0][0]
    y = depart[1][0]
    xt = x
    yt = y
    cout = 0
    tmp = np.copy(cellules)
    circuit = []
    axeP = "H"
    while (cout<m):
        pos = []
        if axeP == "H":
            x, y, fait = explore_gauche(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
            if not fait:
                x, y, fait = explore_bas(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                if not fait:
                    x, y, fait = explore_haut(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                    if not fait:
                        x, y, fait = explore_droite(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                        if not fait:
                            return False, cout, tmp
                        
            pos.append((x, y))
            xt = x
            yt = y
            cout += 1
        else:
            x, y, fait = explore_bas(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
            if not fait:
                x, y, fait = explore_gauche(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                if not fait:
                    x, y, fait = explore_droite(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                    if not fait:
                        x, y, fait = explore_haut(n, x, y, xt, yt, tmp, verticaux, horizontaux, butx, buty)
                        if not fait:
                            return False, cout, tmp
            pos.append((x, y))
            xt = x
            yt = y
            cout += 1
            
        if (x == butx and y == buty):
            print("Trouvé")
            return True, cout, tmp
        if pos in circuit:
            print("Boucle")
            axeP = "V" if axeP == "H" else "H"
            circuit = []
        circuit.append(pos)
    return False, cout, tmp



# print(recherche_opti(generateRandomInstances(8,2)[0],generateRandomInstances(8,2)[1],generateRandomInstances(8,2)[2]))
