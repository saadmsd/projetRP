# Questions

# Partie 1

## Question 1

la representation des états comporte 1 matrice :

- 1 matrice de taille $n*n$ representant les places des k robots

- L'etat final est l'état où la cible et le robot sont sur la meme case dans la matrice
  
## Question 2

- k robots
- $n^2$ cases

- pour 1 robot on a :
$$n^2 solutions$$
- pour 2 robots on a :
$$(n^2) * (n^2-1)$$
- donc pour $k$ robots on a :
$$\prod_{i=0}^{k-1} (n^2 - i)$$

## Question 3

- $5^k  - 1$

  - 5 : gauche droite haut bas et ne rien faire
  - k : nombre de robots
  - -1: etat simmilaire a l'etat d'avant


# Partie 2

## Question 1

Exemple : 

a :
|  |  |  |t |             
|--|--|--|--|
|  |  |  |  | 
|  |  |  |  |
|r1|  |  |  |

h1=2

------1----> 

b : 
|r1|  |  | t|
|--|--|--|--|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

h1 = 1

------1---->

c : 
|  |  |  | r1,t|
|--|--|--|--|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

h1 = 0

l'heuristique est coincidente, h1(but) = 0
l'heuristique est monotone, h1(n,m) peut etre egale soit à :
le cout de chaque transition est de 1

$h1(a)-h1(b)=1 <= 1$ 

$h1(a)-h1(c)=2 <= 1+1$ 

$h1(b)-h1(c)=1 <= 1$ 

par définition elle est donc minorante

PROBLEME à verifier avec Saad, pdt la recherche, il faut enlever le robot de la position de depart (si on revient au depart, le robot se prend lui meme pour un mur)