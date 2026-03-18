class  kitob:
    
    def __init__(self, arg1, arg2, arg3, arg4, arg5,arg6, arg7, arg8, arg9, arg10):
        self.nomi = arg1
        self.rangi = arg2
        self.shakli = arg3
        self.varaqlarsoni = arg4
        self.bolimlarsoni = arg5
        self.muallifi = arg6
        self.chiqarilganJoyi = arg7
        self.SinfUchun = arg8
        self.tarjimon = arg9
        self.kitobMaqsadi = arg10
    def __str__(self):
     return  "nomi:"  + self.nomi + " rangi:" +self.rangi + " shakli:" +self.shakli +" varaqlarsoni:" + str(self.varaqlarsoni) + " bolimlarsoni:" +str(self.bolimlarsoni) + " muallifi:"+self.muallifi + " chiqarilganjoy:" +self.chiqarilganJoyi + " SinfUchun:" +self.SinfUchun + " tarjimon:" +self.tarjimon + " kitobMaqsadi:" +self.kitobMaqsadi
    def betlarsoni(self):
        print("betlarsoni " + str(self.varaqlarsoni/2 ))
uzgaruvchi = kitob("biologiya", "oq", "tortburchak",350, "10", "N.A.Umarova", "Toshkent viloyati", " 8-sinf uchun moljallangan", "M.A.Rahimova", "odam salomatligi haqida")
uzgaruvchi.nomi = "kimyo📚"
uzgaruvchi.betlarsoni()
print(uzgaruvchi)      
 
    
                                                                                                                                                                                                                                                                                                                                                                                                       