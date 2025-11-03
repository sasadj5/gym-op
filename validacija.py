import datetime
import podaci

#validacija da_ne

def validacija_da_li(s):
    while True:
        pom = input(s).strip().lower()
        if pom == "da" or pom == "ne":
            return pom
        else:
            print("\nPogresan unos")

#validacija radnje

def validacija_radnje(gornja_granica):
    while True:
        broj = validacija_broja(f"\nUnesite opciju (1-{gornja_granica}): ")

        if 0 <= broj <= gornja_granica:
            return broj
        else:
            print("\nPogresan unos")

#validacija broja

def validacija_broja(s):
    while True:
        pom = input(s).strip()

        try:
            broj = int(pom)
            return broj
        except ValueError:
            print("\nPogresan unos")

#validacija stringa

def validacija_stringa(s):
    while True:
        string = input(s).strip().lower()

        if all(c == " " or c.isalpha() for c in string) and string != "":
            return string
        else:
            print("\nPogresan unos")

#validacija vremena

def validacija_vremena(s,f):
    while True:
        pom = input(s).strip()

        try:
            vreme = datetime.datetime.strptime(pom,f)
            return vreme
            #return vreme.strftime(f)
        except ValueError:
            print("\nPogresan unos")

#validacija granice

def validacija_granice(mini, maxi, s):
    while True:
        if maxi>=mini:
            return maxi
        else:
            print("\nPogresan unos")
            maxi = validacija_vremena(s, "%H:%M")

#validacija sifre termina

def validacija_sifre_termina(s):
    while True:
        sifra_termina = input(s).strip().lower()

        if sifra_termina in podaci.termini and len(sifra_termina) == 6:
            return sifra_termina
        else:
            print("\nPogresan unos")

#validacija sifre treninga

def validacija_sifre_treninga(s):
    while True:
        sifra_treninga = input(s).strip().lower()

        if sifra_treninga in podaci.treninzi and len(sifra_treninga) == 4:
            return sifra_treninga
        else:
            print("\nPogresan unos")

#validacija lozinke

def validacija_lozinke(s, radnja, korisnicko_ime):
    while True:
        lozinka = input(s).strip().lower()

        if len(lozinka)>6 and any(char.isdigit() for char in lozinka):
            if radnja == "prijava":
                if lozinka == podaci.registrovani[korisnicko_ime]["lozinka"]:
                    return lozinka
                else:
                    print("\nPogresan unos")
            else:
                return lozinka
        else:
            print("\nPogresan unos")

#validacija paketa

def validacija_paketa(s):
    while True:
        paket = input(s).strip().lower()

        if paket == "standardni" or paket == "premium":
            return paket
        else:
            print("\nPogresan unos")

#validacija rezervisano mesto

def validacija_rezervisano_mesto(s):
    while True:
        rezervisano_mesto = input(s).strip().lower()

        for kljuc, vrednost in podaci.tabela.items():
            if rezervisano_mesto in vrednost and vrednost[rezervisano_mesto] == "x":
                return rezervisano_mesto

        print("\nPogresan unos")

#validacija nerezervisano mesto

def validacija_nerezervisano_mesto(s):
    while True:
        rezervisano_mesto = input(s).strip().lower()

        for kljuc, vrednost in podaci.tabela.items():
            if rezervisano_mesto in vrednost and vrednost[rezervisano_mesto] != "x":
                return rezervisano_mesto

        print("\nPogresan unos")

#validacija popunjen termin

def validacija_popunjen_termin():
    popunjeno = True

    for kljuc, vrednost in podaci.tabela.items():
        for kljuc2, vrednos2 in vrednost.items():
            if vrednos2 != "x":
                popunjeno = False
                break

    if popunjeno:
        print("\nTermin je popunjen")

    return popunjeno

#validacija postojanja

def validacija_in(s,recnik):
    while True:
        pom = input(s).strip().lower()

        if pom in recnik:
            return pom
        else:
            print("\nPogresan unos")

#validacija nepostojanja

def validacija_not_in(s,recnik):
    while True:
        pom = input(s).strip().lower()

        if pom not in recnik:
            return pom
        else:
            print("\nPogresan unos")

#validacija instruktora programa

def validacija_instruktor_program(naziv_programa, korisnicko_ime):
    linije = podaci.programi[naziv_programa]["instruktori"].split(",")

    for i in range(0, len(linije)):
        linije[i] = linije[i].strip()

        if korisnicko_ime == linije[i]:
            return True

    return False

#validacija id_rezervacije

#greska =

#validacija istekle rezervacije

def validacija_istekle_rezervacije():
    id_rezervacije = int(input("\nId rezervacije: ").strip().lower())
    sifra_termina = podaci.rezervacije[id_rezervacije]["sifra_termina"]

    if podaci.termini[sifra_termina]["datum_odrzavanja"] >= datetime.date.today():
        return id_rezervacije
    else:
        print("\nRegistracija je istekla")
        return "istekla"

def validacija_instruktora_i_dana(s, recnik):
    while True:
        pom = input(s)

        linije = pom.split()

        vrednost = None

        prekid = False

        for i in range(0,len(linije)):
            linije[i] = linije[i].strip()

            if linije[i] in recnik:
                vrednost = ", ".join(linije)
            else:
                prekid = True
                break

        if not prekid:
            return vrednost
        else:
            print("\nPogresan unos")
