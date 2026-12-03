class Atom():

    def __init__(self, nummer):
        self.nummer = nummer
    
    def __atom__(self):
        atome = ['Wasserstoff', 'Helium', 'Lithium', 'Beryllium',
                'Bor', 'Kohlenstoff', 'Stickstoff', 'Sauerstoff',
                'Fluor', 'Neon', 'Natrium', 'Magnesium', 
                'Aluminium', 'Silicium', 'Phosphor', 'Schwefel', 
                'Chlor', 'Argon', 'Kalium', 'Calcium', 'Scandium', 
                'Titan', 'Vanadium', 'Chrom', 'Mangan', 'Eisen', 'Cobalt', 
                'Nickel', 'Kupfer', 'Zink', 'Gallium', 'Germanium', 'Arsen', 
                'Selen', 'Brom', 'Krypton']
        self.nummer = int(input("Geben Sie die Ordnungszahl des Atoms ein: "))
        return ("Das Atom mit der Ordnungszahl "+ str(self.nummer)+ " ist "+ atome[self.nummer - 1])

print(Atom(0).__atom__())
