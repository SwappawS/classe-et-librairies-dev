class Yoshi:
    def __init__(self, couleur, pouvoir, nombre, rareté, grandeur):#graneur est en cm
        self.couleur = couleur
        self.pouvoir = pouvoir
        self.nombre  = nombre
        self.rareté  = rareté
        self.grandeur = grandeur


    def apparait(self):
        print(f"Le {self.couleur} apparait.")
    def meurt(self):
        print(f"Le {self.couleur} meurt.N'à tu pas honte ?")

mon_yoshi1 = Yoshi( "Vert", "moyen", "2", "commun", "140")
mon_yoshi1.apparait()  
mon_yoshi1.meurt()
mon_yoshi2 = Yoshi("rouge", "fort", "1", "rare", "175")
mon_yoshi2.apparait()
mon_yoshi2.meurt()