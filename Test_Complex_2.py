ELEMENTE = { 1:("H", "Wasserstoff", 1), 2:("He", "Helium", 0),
    3:("Li", "Lithium", None), 4:("Be", "Beryllium", None),
    5:("B", "Bor", 3), 6:("C", "Kohlenstoff", 4), 7: ("N", "Stickstoff", 3),
    8:("O", "Sauerstoff", 2), 9:("F", "Fluor", 1), 10:("Ne", "Neon", 0),
    11:("Na", "Natrium", None), 12:("Mg", "Magnesium", None),
    13:("Al", "Aluminium", None), 14:("Si", "Silicium", 4),
    15:("P", "Phosphor", 3), 16:("S", "Schwefel", 2),
    17:("Cl", "Chlor", 1), 18:("Ar", "Argon", 0), 19: ("K", "Kalium", None),
    20:("Ca", "Calcium", None), 21:("Sc", "Scandium", None), 
    22:("Ti", "Titan", None), 23:("V", "Vanadium", None), 
    24:("Cr", "Chrom", None), 25:("Mn", "Mangan", None),
    26:("Fe", "Eisen", None), 27:("Co", "Cobalt", None), 
    28:("Ni", "Nickel", None), 29:("Cu", "Kupfer", None), 
    30:("Zn", "Zink", None), 31:("Ga", "Gallium", None),  
    32:("Ge", "Germanium", None), 33:("As", "Arsen", 3), 
    34:("Se", "Selen", 2), 35:("Br", "Brom", 1), 36:("Kr", "Krypton", 0),
    }


class Atom:
    def __init__(self, index, ordnungszahl):
        if ordnungszahl not in ELEMENTE:
            raise ValueError("Unbekannte Ordnungszahl: "+str(ordnungszahl))
        self.index = index                #Nummere vo Atom ide Molekül
        self.ordnungszahl = ordnungszahl

    @property #es verbindet Symbol zu e bestimmti Ordnigszahl
    def symbol(self):
        return ELEMENTE[self.ordnungszahl][0]

    @property #s Gliiche wie oobe, eifach mit de Name vom Atom
    def name(self):
        return ELEMENTE[self.ordnungszahl][1]

    def __repr__(self):
        return self.symbol+str(self.index)


class Bindung:
    def __init__(self, atom_a, atom_b, ordnung=1):
        self.a = atom_a
        self.b = atom_b
        self.ordnung = ordnung            # es isch eifach wie viili Bindige es het

class Molekuel:
    def __init__(self):
        self.atome = []                   # Liste vo Atöm
        self.bindungen = []               # Liste vo Bindige

    def atom_adden(self, ordnungszahl):
        atom = Atom(len(self.atome) + 1, ordnungszahl)
        self.atome.append(atom)
        return atom

    def atom(self, index):
        if not 1 <= index <= len(self.atome):
            raise ValueError("Es gibt kein Atom "+str(index))
        return self.atome[index - 1]

    def bindung_adden(self, index_a, index_b, ordnung=1):
        if index_a == index_b:
            raise ValueError("Ein Atom kann nicht mit sich selbst verbunden sein")
        if ordnung not in (1, 2, 3):
            raise ValueError("Bindungsordnung muss 1, 2 oder 3 sein")
        a, b = self.atom(index_a), self.atom(index_b)
        if self.bindung_zwischen(a, b):
            raise ValueError(str(a)+" und "+str(b)+" sind schon verbunden")
        self.bindungen.append(Bindung(a, b, ordnung))

    def bindung_zwischen(self, a, b):
        for bindung in self.bindungen:
            if {bindung.a, bindung.b} == {a, b}:
                return bindung
        return None

    def nachbarn(self, atom):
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
            erwartet = ELEMENTE[atom.ordnungszahl][2]
            summe = sum(ordnung for _, ordnung in self.nachbarn(atom))
            if erwartet is not None and summe != erwartet:
                warnungen.append(
                    str(atom)+": Bindungssumme "+str(summe)+", erwartet "+str(erwartet)
                )
        return warnungen

    def ausgeben(self): #das isch Funktion zu was uusgää wird
        for atom in self.atome:
            teile = []                              # leeri Liste
            for nachbar, ordnung in self.nachbarn(atom):
                if ordnung == 1:
                    text = str(nachbar)                  
                else:
                    text = str(nachbar) + " (Ord. " + str(ordnung) + ")"   
                teile.append(text)
    
            nachbarn = ", ".join(teile)             # Kommas
            if nachbarn == "":
                nachbarn = "keine"
    
            print(str(atom) + " " + atom.name + " -> " + nachbarn)
    
    def chiralitaet(self, atom=None, besucht=None):
    # es goot duurm Atom, zerst lueggt es ob es chiral isch, wenn jo, cheggt es jedi Sphäre
        if atom is None:
            for a in self.atome:
                if a.ordnungszahl == 6 and len(self.nachbarn(a)) == 4:
                    if self.chiralitaet(a, []):
                        print(str(a) + " ist chiral.")
                    else:
                        print(str(a) + " ist nicht chiral.")
                else:
                    continue
            return

        # jetzte lueggt es nach Sphärene, isch rekursiv
        if besucht is None:
            besucht = []

        #do macht es e Wäg wo es lueggt, wie es wiitergoot
        pfad = besucht + [atom]

        # fir alli Substituentene: (Ordnigszaal, Liste vo siini eigeni Substituent-Räng)
        rang = []
        for nachbar, bindung in self.nachbarn(atom):
            if not besucht or nachbar != besucht[-1]: #s -1 isch zum Atom skippe wo es gsii isch
                if nachbar in pfad: 
                    rang.append((nachbar.ordnungszahl, ((0, pfad.index(nachbar)),))) 
                        #wenn de Nochbor scho vorcho isch, wirds Ring gschlosse
                else: 
                    rang.append(self.chiralitaet(nachbar, pfad))
                        #wenn de Nochbor nit scho vorcho isch, wirds rekursiv added
            for i in range(bindung-1):
                rang.append((nachbar.ordnungszahl, ()))
                    #bii Doppelbindige wird es nomol hinzuegfügt
        if not besucht:
            return len(set(rang)) == 4 
                #set mach doppelt vorchömmendi Branches wäg, also wenn was zwoi mol do isch
                    #wird len nit 4 sii, also nit chiral
        return (atom.ordnungszahl, tuple(sorted(rang)))
            #tuple demit Liste unverändert isch und sortiert


def frage_zahl(text, minimum, maximum):
    while True:
        eingabe = input(text)

        if not eingabe.isdigit():
            print("Das ist keine Zahl.")
            continue #das lueggt ob es e Zahl isch oder nid,
                        #wenn nid chasch es wieder iigää

        zahl = int(eingabe)

        if zahl < minimum or zahl > maximum:
            print("Die Zahl muss zwischen " + str(minimum) + " und " + str(maximum) + " liegen.")
            continue
                #lueggt eifach ob es ide Range isch
        return zahl


def molekuel_input():
    mol = Molekuel()

    # Atöm
    anzahl = frage_zahl("Anzahl der Atome: ", 1, 200)
    for i in range(1, anzahl + 1):
        z = frage_zahl("Ordnungszahl von Atom " + str(i) + ": ", 1, 36)
        atom = mol.atom_adden(z)
        print("  -> Atom " + str(i) + " ist " + atom.name)

    # Bindige
    anzahl_b = frage_zahl("Anzahl der Bindungen: ", 0, 500)
    for i in range(1, anzahl_b + 1):
        print("Bindung " + str(i) + ":")
        a = frage_zahl("  Atom A: ", 1, anzahl)
        b = frage_zahl("  Atom B: ", 1, anzahl)
        ordnung = frage_zahl("  Bindungsordnung (1-3): ", 1, 3)
        mol.bindung_adden(a, b, ordnung)

    return mol


if __name__ == "__main__":
    mol = molekuel_input()
    mol.ausgeben()
    for w in mol.validiere():
        print("Warnung:", w)
    mol.chiralitaet()