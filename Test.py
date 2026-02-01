class Auto:
    def __init__(self, marke="Beispielauto", modell="Beispielmodell"):
        self.marke = marke
        self.modell = modell

    def set_auto(self, marke, modell):
        self.marke = marke
        self.modell = modell

    def describe(self):
        return f"Das Auto ist ein {self.marke} {self.modell}."


class BMW(Auto):
    def __init__(self, modell="default"):
        # Marke ist bei BMW immer "BMW", Modell kommt als Parameter
        super().__init__(marke="BMW", modell=modell)

    def describe(self):
        # Methode überschreiben (Polymorphie)
        return f"Dieses Fahrzeug ist ein BMW, Modell: {self.modell} (Freude am Fahren 😄)."

class VW(Auto):
    def __init__(self, modell="default"):
        # Marke ist bei BMW immer "BMW", Modell kommt als Parameter
        super().__init__(marke="VW", modell=modell)

    def fahren(self):
        # Methode überschreiben (Polymorphie)
        return f"Dieses Fahrzeug ist ein VW, Modell: {self.modell} (fahre schneller als beamer)."



# --- Demo ---
a = Auto()
print(a.describe())

b = BMW("M3")
print(b.describe())

c = Auto()
print(c.describe())

VW_auto_1 = VW("Golf 4")
print(VW_auto_1.fahren())

