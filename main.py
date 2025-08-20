
def kopaytma(*args):
    natija = 1
    for son in args:
        natija *= son
    return natija


def foydalanuvchi_info(**kwargs):
    for kalit, qiymat in kwargs.items():
        print(f"{kalit.capitalize()}: {qiymat}")


def matn_uzunligi(*args):
    for matn in args:
        print(f"'{matn}' uzunligi: {len(matn)} ta belgi")


def musbat_sonlar(*args):
    musbat = [son for son in args if son > 0]
    return musbat


def foydalanuvchi_full(*args, **kwargs):
    print("Qo‘shimcha ma’lumotlar (*args):")
    for i, qiymat in enumerate(args, 1):
        print(f"{i}) {qiymat}")
    
    print("\nFoydalanuvchi haqidagi asosiy ma’lumotlar (**kwargs):")
    for kalit, qiymat in kwargs.items():
        print(f"{kalit.capitalize()}: {qiymat}")


print("1) Ko‘paytma:", kopaytma(2, 3, 4))  

print("\n2) Foydalanuvchi info:")
foydalanuvchi_info(ism="Ali", yosh=20, kasb="Dasturchi")

print("\n3) Matn uzunligi:")
matn_uzunligi("Salom", "Python", "Dasturlash")

print("\n4) Musbat sonlar:", musbat_sonlar(-5, 0, 3, 7, -2, 10))

print("\n5) To‘liq foydalanuvchi:")
foydalanuvchi_full("Sportni yaxshi ko‘radi", "Python o‘rganadi", ism="Dilshod", yosh=18, kasb="Talaba")
