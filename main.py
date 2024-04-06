import numpy as np
import random
from matplotlib import pyplot as plt
from IPython.display import clear_output
from collections import deque
import time
import heapq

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

def explore_gauche(n, x, y, tmp, verticaux, horizontaux, butx, buty, render=False):
    # Exploration gauche
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n, x, y, xt, yt-1, tmp, verticaux, "gauche") and not (x == butx and y == buty):
        
        xt = x
        yt = y-1
        
        tmp = maj_pos(x, y, xt, yt, tmp)
        if render:
            clear_output(wait=True)
            showgrid(n,tmp,verticaux,horizontaux)
            print("gauche")
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_bas(n, x, y, tmp, verticaux, horizontaux, butx, buty, render=False):
    # Exploration bas
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n,  x, y, xt+1, yt, tmp, horizontaux, "bas") and not (x == butx and y == buty):
        
        xt = x+1
        yt = y
        
        tmp = maj_pos(x, y, xt, yt, tmp)
        if render:
            clear_output(wait=True)
            showgrid(n,tmp,verticaux,horizontaux)
            print("bas")
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_droite(n, x, y, tmp, verticaux, horizontaux, butx, buty, render=False):
    # Exploration droite
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n,  x, y, xt, yt+1, tmp, verticaux, "droite") and not (x == butx and y == buty):
        
        xt = x
        yt = y+1
        
        tmp = maj_pos(x, y, xt, yt, tmp)
        if render:
            clear_output(wait=True)
            showgrid(n,tmp,verticaux,horizontaux)
            print("droite")
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait

def explore_haut(n, x, y, tmp, verticaux, horizontaux, butx, buty, render=False):
    # Exploration haut
    fait = False
    xt = x
    yt = y
    while not rencontre_obstacle(n,  x, y, xt-1, yt, tmp, horizontaux, "haut") and not (x == butx and y == buty):
        
        xt = x-1
        yt = y
        
        tmp = maj_pos(x, y, xt, yt, tmp)
        if render:
            clear_output(wait=True)
            showgrid(n,tmp,verticaux,horizontaux)
            print("haut")
        x = xt
        y = yt
        #print(x, y)
        fait = True
    return x, y, fait


def recherche_arborescente(m, cellules, verticaux, horizontaux, render=False):
    """
    Recherche arborescente en largeur pour trouver une solution optimale
    m : nombre de mouvements maximum
    cellules : matrice des cellules
    verticaux : murs verticaux
    horizontaux : murs horizontaux
    render : affichage des étapes
    """
    n = len(cellules)
    but = np.where(cellules==-1)
    # coordonnées de la cible
    butx = but[0][0]
    buty = but[1][0]
    depart = np.where(cellules == 1)
    # coordonnées de départ
    x = depart[0][0]
    y = depart[1][0]
    cout = 0
    tmp = np.copy(cellules)
    path = []
    path.append((x, y))
    best_path = []
    queue = deque([(tmp, x, y, cout, path)])
    min_cost = float('inf')
    
    while queue:
        current, x, y, cost, path = queue.popleft() # on récupère le premier élément de la file
        if cost > m or cost >= min_cost: # on arrête si on a dépassé le nombre de mouvements maximum ou si on a déjà trouvé un chemin plus court
            break
        
        if x == butx and y == buty: # on a atteint la cible
            min_cost = min(min_cost, cost) # on met à jour le coût minimum
            if min_cost == cost: # on met à jour le meilleur chemin
                best_path = path
            continue
        
        tmp = np.copy(current)
        
        # Exploration gauche
        xt, yt, fait = explore_gauche(n, x, y, tmp, verticaux, horizontaux, butx, buty)
        if fait:
            queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)]))
        
        tmp = np.copy(current)
        
        # Exploration bas
        xt, yt, fait = explore_bas(n, x, y, tmp, verticaux, horizontaux, butx, buty)
        if fait:
            queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)]))
        
        tmp = np.copy(current)
        
        # Exploration droite
        xt, yt, fait = explore_droite(n, x, y, tmp, verticaux, horizontaux, butx, buty)
        if fait:
            queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)]))
        
        tmp = np.copy(current)
        
        # Exploration haut
        xt, yt, fait = explore_haut(n, x, y, tmp, verticaux, horizontaux, butx, buty)
        if fait:
            queue.append((tmp, xt, yt, cost+1, path + [(xt, yt)]))
    
    if render and min_cost != float('inf'): # on affiche la solution si elle existe
        show_solution(n, cellules, verticaux, horizontaux, best_path)
    else:
        print("Pas de solution trouvée")
    
    return min_cost, best_path

def show_solution(n, cellules, verticaux, horizontaux, path):
    """ Affiche graphiquement la solution trouvée
    """
    tmp = np.copy(cellules)
    x, y = path[0]
    for xt, yt in path[1:]:
        clear_output(wait=True)
        showgrid(n,tmp,verticaux,horizontaux)
        time.sleep(0.5)
        tmp = maj_pos(x, y, xt, yt, tmp)
        print(x, y)
        x, y = xt, yt
    clear_output(wait=True)
    showgrid(n,tmp,verticaux,horizontaux)
    print("Solution trouvée")


# print(recherche_opti(generateRandomInstances(8,2)[0],generateRandomInstances(8,2)[1],generateRandomInstances(8,2)[2]))


#*******************************Partie 2*********************************

#Question 9

# Avec heuristique h1 on a : 
#- 2 si le robot et la cible ne sont pas sur la meme ligne ou colonne.
#- 1 si le robot et la cible sont sur la meme cible ou colonne.
#- 0 si le robot et la cible sont sur la meme case.

# Définition de la fonction heuristique h1
def h1(position, cible):

    ligne, col = position

    ciblex = cible[0][0]
    cibley = cible[1][0]


    if ligne != ciblex and col != cibley: # Si le robot et la cible ne sont pas sur la même ligne ou colonne
        return 2
    elif ligne == ciblex and col == cibley: # Si le robot et la cible sont sur la même case
        return 0
    else:
        return 1 # Si le robot et la cible sont sur la même ligne ou colonne


# Définition de la fonction A*
def A_star(m, cellules, verticaux, horizontaux):
    
    path = []
    n = len(cellules)
    tmp = np.copy(cellules)
    position = np.where(cellules == 1)
    cible = np.where(cellules == -1)

    etat_dev = (0, (position[0][0], position[1][0]))
    path.append((position[0][0], position[1][0]))
    etat_fils = []
    #print(f"etat_dev = {etat_dev}")

    etat_ouverts = []
    etat_fermes = []
    etat_fermes.append(etat_dev)
    # On explore les 4 directions possibles qu'on ajoutera à la liste des états fils
    x,y,fait = explore_haut(n, position[0][0], position[1][0], tmp, verticaux, horizontaux, cible[0][0], cible[1][0])
    etat_fils.append((1, (x, y)))
    x,y,fait = explore_bas(n, position[0][0], position[1][0], tmp, verticaux, horizontaux, cible[0][0], cible[1][0])
    etat_fils.append((1, (x, y)))
    x,y,fait = explore_gauche(n, position[0][0], position[1][0], tmp, verticaux, horizontaux, cible[0][0], cible[1][0])
    etat_fils.append((1, (x, y)))
    x,y,fait = explore_droite(n, position[0][0], position[1][0], tmp, verticaux, horizontaux, cible[0][0], cible[1][0])
    etat_fils.append((1, (x, y)))
    #print(f"etat_fils = {etat_fils}")

    for etat,index in zip(etat_fils, range(len(etat_fils))):
        if etat[1] == cible: # Si on a atteint la cible
            return path.append((etat[1][0], etat[1][1])) # On termine la recherche et on retourne le chemin
        
        etat_ouverts.append((etat[0]+h1(etat[1], cible), etat[1])) # On ajoute le coût de l'heuristique h1
            
    print(f"etat_ouverts debut = {etat_ouverts}") #liste des états ouverts composés du cout f = h1+g et de la position
    

    while etat_ouverts!=[]:
        min = etat_ouverts[0][0]
        etat_min = etat_ouverts[0]
        for etat in etat_ouverts:
            for ferme in etat_fermes:
                # On cherche le coût minimum et on vérifie que l'état n'est pas déjà fermé
                # peut etre un probleme si le cout de l'etat est inferieur a celui de l'etat fermé si ce sont les memes
                if etat[0] < min and ferme[1] != etat[1]: 
                    min = etat[0]
                    etat_min = etat
        
        print(f"min = {min}, etat_min = {etat_min}")
        etat_ouverts.remove(etat_min)
        etat_fermes.append(etat_min)
        etat_dev = etat_min
        etat_fils = []

        x,y,fait = explore_haut(n, etat_dev[1][0], etat_dev[1][1], tmp, verticaux, horizontaux, cible[0][0], cible[1][0])
        etat_fils.append((etat_dev[0]+1, (x, y)))
        x,y,fait = explore_bas(n, etat_dev[1][0], etat_dev[1][1], tmp, verticaux, horizontaux, cible[0][0], cible[1][0])
        etat_fils.append((etat_dev[0]+1, (x, y)))
        x,y,fait = explore_gauche(n, etat_dev[1][0], etat_dev[1][1], tmp, verticaux, horizontaux, cible[0][0], cible[1][0])
        etat_fils.append((etat_dev[0]+1, (x, y)))
        x,y,fait = explore_droite(n, etat_dev[1][0], etat_dev[1][1], tmp, verticaux, horizontaux, cible[0][0], cible[1][0])
        etat_fils.append((etat_dev[0]+1, (x, y)))
        print(f"etat_fils = {etat_fils}")
        

        for etat,index in zip(etat_fils, range(len(etat_fils))):
            if etat[1] == cible: # Si on a atteint la cible
                return path.append((etat[1][0], etat[1][1])) # On termine la recherche et on retourne le chemin
            
            etat_ouverts.append((etat[0]+h1(etat[1], cible), etat[1])) # On ajoute le coût de l'heuristique h1
            
        
        
        for etatO in etat_ouverts:
            for etatF in etat_fermes:
                if etatO[1] == etatF[1]:
                    etat_ouverts.remove(etatO)
        print(f"etat_ouverts = {etat_ouverts}")
        print(f"etat_fermes = {etat_fermes}")

    print("ici")
    print(f"etat_fermes = {etat_fermes}")
    return None  # Si aucun chemin n'est trouvé



#*******************************Test*********************************#

cellulesTest = [[0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 1, 0, 0, 0, 0, -1]]

cellulesTest_np = np.array(cellulesTest)

but = np.where(cellulesTest_np == -1)

print(f"cellulesTest = {cellulesTest_np}")

verticaux = [[0, 0, 1, 0, 0, 1, 0],
[0, 0, 1, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 1, 0],
[0, 0, 1, 0, 1, 0, 0],
[0, 0, 1, 0, 1, 0, 0],
[0, 0, 0, 0, 0, 1, 0],
[1, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 1, 1, 0, 0]]

horizontaux = [[0, 0, 0, 0, 0, 0, 0, 1],
[0, 1, 0, 0, 0, 0, 1, 1],
[0, 0, 0, 1, 1, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0],
[1, 0, 0, 1, 1, 1, 0, 0],
[1, 1, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0]]

verticaux_np = np.array(verticaux)
horizontaux_np = np.array(horizontaux)

print(f"verticaux = {verticaux_np}, horizontaux = {horizontaux_np}")


print(f"A_star(10, cellulesTest_np, verticaux_np, horizontaux_np): {A_star(10, cellulesTest_np, verticaux_np, horizontaux_np)}")

    