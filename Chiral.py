ELEMENTE = { 1:("H", "Wasserstoff", 1), 2:("He", "Helium", 0), 3:("Li", "Lithium", None), 4:("Be", "Beryllium", None),5:("B", "Bor", 3), 6:("C", "Kohlenstoff", 4), 7: ("N", "Stickstoff", 3),8:("O", "Sauerstoff", 2), 9:("F", "Fluor", 1), 10:("Ne", "Neon", 0),11:("Na", "Natrium", None), 12:("Mg", "Magnesium", None),13:("Al", "Aluminium", None), 14:("Si", "Silicium", 4),15:("P", "Phosphor", 3), 16:("S", "Schwefel", 2),17:("Cl", "Chlor", 1), 18:("Ar", "Argon", 0), 19: ("K", "Kalium", None),20:("Ca", "Calcium", None), 21:("Sc", "Scandium", None), 22:("Ti", "Titan", None), 23:("V", "Vanadium", None), 24:("Cr", "Chrom", None), 25:("Mn", "Mangan", None),26:("Fe", "Eisen", None), 27:("Co", "Cobalt", None), 28:("Ni", "Nickel", None), 29:("Cu", "Kupfer", None), 30:("Zn", "Zink", None), 31:("Ga", "Gallium", None),  32:("Ge", "Germanium", None), 33:("As", "Arsen", 3), 34:("Se", "Selen", 2), 35:("Br", "Brom", 1), 36:("Kr", "Krypton", 0),}


class Atom:
    def __init__(self, nr, ordnungnr):
        if ordnungnr not in ELEMENTE:
            raise ValueError("Falsche Ordnungszahl: "+str(ordnungnr))
        self.nr = nr                #Nummere vo Atom ide Molekül
        self.ordnungnr = ordnungnr
        self.symbol = ELEMENTE[ordnungnr][0]
        self.name = ELEMENTE[ordnungnr][1]
    def __str__(self):
        return self.symbol + str(self.nr)


class Bindungen:
    def __init__(self, a, b, ordnung= 1):
        self.a = a
        self.b = b
        self.ordnung = ordnung            # es isch eifach wie viili Bindige es het

class Molekul:
    def __init__(self):
        self.atome = []                   # Liste vo Atöm
        self.bindungen = []               # Liste vo Bindige

    def atom_adden(self, ordnugnnr):
        atom = Atom(len(self.atome) +1, ordnugnnr)
        self.atome.append(atom)
        return atom

    def atom(self, nr):
        if not 1 <= nr <= len(self.atome):
            raise ValueError("Es gibt kein Atom "+str(nr))
        return self.atome[nr-1]

    def bindung_adden(self, nr_a, nr_b, ordnung=1):
        if nr_a==nr_b:
            raise ValueError("Ein Atom kann nicht mit sich selbst verbunden sein")
        if ordnung not in (1, 2, 3):
            raise ValueError("Bindungsordnung muss 1, 2 oder 3 sein")
        a, b = self.atom(nr_a), self.atom(nr_b)
        for bindung in self.bindungen:
            if {bindung.a, bindung.b} == {a, b}:
                raise ValueError(str(a)+" und "+str(b)+" sind schon verbunden")
        self.bindungen.append(Bindungen(a, b, ordnung))

    def nachbar(self, atom):
        #Liste vo (Nachbaratom, Bindungsgsordnung).
        ergebnis = []
        for bindung in self.bindungen:
            if bindung.a is atom:
                ergebnis.append((bindung.b, bindung.ordnung))
            elif bindung.b is atom:
                ergebnis.append((bindung.a, bindung.ordnung))
        return ergebnis

    def validiere(self):
        #giit e Liste vo Warnige zrugg (leer = alles isch guet)
        warnungen = []
        for atom in self.atome:
            erwartet = ELEMENTE[atom.ordnungnr][2]
            s = sum(ordnung for _, ordnung in self.nachbar(atom))
            if erwartet is not None and s != erwartet:
                warnungen.append(
                    str(atom)+": Summe "+str(s)+", erwartet "+str(erwartet)
                )
        return warnungen

    def output(self): #das isch Funktion zu was uusgää wird
        for atom in self.atome:
            teile = []                              # leeri Liste
            for n, ordnung in self.nachbar(atom):
                if ordnung==1:
                    text =str(n)                  
                else:
                    text = str(n) + " (" + str(ordnung) + ")"   
                teile.append(text)
    
            n= ", ".join(teile)             # Kommas
            if n =="":
                n="keine"
    
            print(str(atom) + " -> " + n)
    
    def chiralitaet(self, atom=None, gewesen=None):
    # es goot duurm Atom, zerst lueggt es ob es chiral isch, wenn jo, cheggt es jedi Sphäre
        if atom is None:
            for a in self.atome:
                if a.ordnungnr==6 and len(self.nachbar(a))==4:
                    if self.chiralitaet(a, []):
                        print(str(a) + " ist chiral mit der Konfiguration "+self.r_oder_s(a))
                        #wieso printet das numme "ist chiral"???????
                        chiral = True
                    else:
                        print(str(a) + " ist nicht chiral.")
                        chiral = False
                else:
                    continue
            return

        # jetzte lueggt es nach Sphärene, isch rekursiv
        if gewesen is None:
            gewesen = []

        #do macht es e Wäg wo es lueggt, wie es wiitergoot
        pfad = gewesen + [atom]

        # fir alli Substituentene: (Ordnigszaal, Liste vo siini eigeni Substituent-Räng)
        rang = []
        for nachbar, bindung in self.nachbar(atom):
            if not gewesen or nachbar != gewesen[-1]: #s -1 isch zum Atom skippe wo es gsii isch
                if nachbar in pfad: 
                    rang.append((nachbar.ordnungnr, ((0, pfad.index(nachbar)),))) 
                        #wenn de Nochbor scho vorcho isch, wirds Ring gschlosse
                else: 
                    rang.append(self.chiralitaet(nachbar, pfad))
                        #wenn de Nochbor nit scho vorcho isch, wirds rekursiv added
            for i in range(bindung-1):
                rang.append((nachbar.ordnungnr, ()))
                    #bii Doppelbindige wird es nomol hinzuegfügt
        if not gewesen:
            return len(set(rang)) == 4 
                #set mach doppelt vorchömmendi Branches wäg, also wenn was zwoi mol do isch
                    #wird len nit 4 sii, also nit chiral
        return (atom.ordnungnr, tuple(sorted(rang)))
            #tuple demit Liste unverändert isch und sortiert

    def r_oder_s(self, atom):
        #I guess zerst Nochbore uuswääle 
        nachbar = [n for n, bindung in self.nachbar(atom)]
        #Prioritäte entscheide
        rang = [self.chiralitaet(n, [atom]) for n in nachbar]

        #wiil ATöm im Uhrzeigersinn iitrage wärde, wird es immer wenn de nöggste Atom 
            #e höheri CIP-Priorität het, +1. D.h., wenn alli richtig geordnet sind, oder zwoi richtig egordnet sind
            #(was gnueg sii sött) bliibt es R, wiil im Uhrzeigersinn isch es scho R
        falsch = 0
        for i in range(4):
            for j in range(i + 1, 4):
                if rang[i] < rang[j]:
                    falsch += 1
        if falsch%2 ==0: 
            return "R."
        else: 
            return "S."

def regeln_print():
    print("Geben Sie bitte den Molekül so ein, dass die Atome um C im Uhrzeigersinn nummeriert sind.")
def frage_zahl(txt, min, max):
    while True:
        eingabe = input(txt)

        if not eingabe.isdigit():
            print("Das ist keine Zahl.")
            continue #das lueggt ob es e Zahl isch oder nid,
                        #wenn nid chasch es wieder iigää

        zahl = int(eingabe)

        if zahl < min or zahl > max:
            print("Die Zahl muss zwischen " + str(min) + " und " + str(max) + " liegen.")
            continue
                #lueggt eifach ob es ide Range isch
        return zahl


def molekuel_input():
    mol = Molekul()

    # Atöm iigää
    anzahl = frage_zahl("Anzahl der Atome: ", 1, 200)
    for i in range(1, anzahl + 1):
        z = frage_zahl("Ordnungszahl von Atom " + str(i) + ": ", 1, 36)
        atom = mol.atom_adden(z)
        print("  -> Atom " + str(i) + " ist " + atom.name)

    # Bindige iigää
    anzahl_b = frage_zahl("Anzahl der Bindungen: ", 0, 500)
    for i in range(1, anzahl_b + 1):
        print("Bindung " + str(i) + ":")
        a = frage_zahl(" Atom A: ", 1, anzahl)
        b = frage_zahl(" Atom B: ", 1, anzahl)
        ordnung = frage_zahl("  Bindungsordnung (1-3): ", 1, 3)
        mol.bindung_adden(a, b, ordnung)

    return mol

regeln_print()
m = molekuel_input()
m.output()  
for x in m.validiere():
    print("Achtung:", x)
m.chiralitaet()
