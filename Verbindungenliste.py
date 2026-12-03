class Atom():

    def __init__(self, nummer):
        self.nummer = nummer
        #Ordnungszahl des Atoms
    
    def __atom__(self):
        atome = ['Wasserstoff', 'Helium', 'Lithium', 'Beryllium',
                'Bor', 'Kohlenstoff', 'Stickstoff', 'Sauerstoff',
                'Fluor', 'Neon', 'Natrium', 'Magnesium', 
                'Aluminium', 'Silicium', 'Phosphor', 'Schwefel', 
                'Chlor', 'Argon', 'Kalium', 'Calcium', 'Scandium', 
                'Titan', 'Vanadium', 'Chrom', 'Mangan', 'Eisen', 'Cobalt', 
                'Nickel', 'Kupfer', 'Zink', 'Gallium', 'Germanium', 'Arsen', 
                'Selen', 'Brom', 'Krypton'] 
        #Liste der Atome mit ihren Ordnungszahlen
        self.nummer = int(input("Geben Sie die Ordnungszahl des Atoms ein: "))
        return ("Das Atom mit der Ordnungszahl "+ str(self.nummer)+ " ist "+ atome[self.nummer - 1])

    def __verbindungen__(self):
        anzahl_atome = int(input("Geben Sie die Anzahl der Atome im Molekül ein: "))
        atome = ['Wasserstoff', 'Helium', 'Lithium', 'Beryllium',
                    'Bor', 'Kohlenstoff', 'Stickstoff', 'Sauerstoff',
                    'Fluor', 'Neon', 'Natrium', 'Magnesium', 
                    'Aluminium', 'Silicium', 'Phosphor', 'Schwefel', 
                    'Chlor', 'Argon', 'Kalium', 'Calcium', 'Scandium', 
                    'Titan', 'Vanadium', 'Chrom', 'Mangan', 'Eisen', 'Cobalt', 
                    'Nickel', 'Kupfer', 'Zink', 'Gallium', 'Germanium', 'Arsen', 
                    'Selen', 'Brom', 'Krypton'] 
        for i in range(anzahl_atome):
            nummer = int(input("Geben Sie die Ordnungszahl des Atoms ein: "))
            verbindungen = int(input("Geben Sie die Anzahl der Verbindungen des Atoms ein: "))
            verbindliste = []
            verbindliste_zahl = []
            for verbindung in range(verbindungen):
                print("Das Atom "+ str(i+1) + " ("+ atome[nummer - 1]+ ") hat eine Verbindung zu: ")
                nummer2 = int(input("Geben Sie die Ordnungszahl des Atoms ein: "))
                verbindliste.append(atome[nummer2 - 1])
                verbindliste_zahl.append()
            print("Die Verbindungen des Atoms "+ atome[nummer - 1]+ " sind: "+ str(verbindliste))
   


print(Atom(0).__verbindungen__())