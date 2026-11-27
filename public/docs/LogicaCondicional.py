from itertools import product

def DisyuncionInclusiva(x,y):
    if not x and y:
        return False
    else:
        return True

def DisyuncionExclusiva(x,y):
    if x != y:
        return True
    else:
        return False

def propoCondi(p,q):
    if p and not q:
        return False
    else:
        return True

def propoBiCondi(p,q):
    if( p != q):
        return False
    else:
        return True

#print(propoBiCondi(True,True))




def tabla1(p,q):
    parte1 = p or not q
    parte2 = p and q

    if parte2:
        return True
    else:
        if parte1:
            return False
        else:
            return True



def es_tautologia():
    for x in product([True, False], repeat = 2):
        p = x[0]
        q = x[1]

    v1 = p and not q
    v2 = v1 and p
    v3 = not v2 or q
    if v3:
        print(f"Tautologia")
        return
    else:
        print(f"No es tautologia")

def falacia():
    for x in product([True, False], repeat=2):
        p = x[0]
        q = x[1]
    v1 = (p and q) or (not p and not q)
    v2 = v1 and p
    v3 = v2 and not q
    if v3:
        print(f"Es falacia")
    else:
        print(f"No es falacia")


def proposicion(p,q,r):
    return not((not p or q) and (not q or r)) or r

def contador(f):
    Tc = 0 # True counter
    Fc = 0 # False counter

    for x in product([True, False], repeat = 3):
        p = x[0]
        q = x[1]
        r = x[2]

        if f(p,q,r):
            Tc += 1
        else:
            Fc += 1
    return Tc, Fc    