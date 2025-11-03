import datetime

#pregled registrovanih

def pregled_registrovanih(recnik):
    print(f"\n{"=" *4} Pregled registrovanih korisnika {"=" *4}")

    if not recnik:
        return False

    print(f"\n| {"korisnicko ime": <20} | {"lozinka": <20} | {"ime": <20} | {"prezime": <20} "
          f"| {"uloga": <20} | {"status": <20} | {"paket": <20} "
          f"| {"datum registracije": <20} | {"pocetak aktivnosti": <20} | {"kraj aktivnosti": <20}")
    print("-" * 200)

    for pom in recnik.values():
       print(f"| {pom["korisnicko_ime"]:<20} | {pom["lozinka"]:<20} | {pom["ime"]:<20} | {pom["prezime"]:<20} "
             f"| {pom["uloga"]:<20} | {pom["status"]:<20} | {pom["paket"]:<20} "
             f"| {pom["datum_registracije"].strftime("%Y-%m-%d"):<20} | {pom["pocetak_aktivnosti"]:<20} | {pom["kraj_aktivnosti"]:<20} ")

#pregled treninga

def pregled_treninga(recnik):
    print(f"\n{"=" * 4} Pregled treninga {"=" * 4}")

    print(f"\n| {"sifra treninga": <20} | {"sifra sale": <20} | {"pocetak": <20} | {"kraj": <20} "
          f"| {"dani": <20} | {"naziv programa": <20}")
    print("-" * 120)

    for pom in recnik.values():
        print(f"| {pom["sifra_treninga"]:<20} | {pom["sifra_sale"]:<20} | {pom["pocetak"].strftime("%H:%M"):<20} "
              f"| {pom["kraj"].strftime("%H:%M"):<20} | {pom["dani"]:<20} | {pom["naziv_programa"]:<20}")

#pregled sala

def pregled_sala(recnik):
    print(f"\n{"=" * 4} Pregled sala {"=" * 4}")

    print(f"\n| {"sifra sale": <20} | {"naziv": <20} | {"broj redova": <20} | {"oznaka mesta u svakom redu": <20}")
    print("-" * 80)

    for pom in recnik.values():
        print(f"| {pom["sifra_sale"]:<20} | {pom["naziv"]:<20} | {pom["broj_redova"]:<20} | {pom["oznaka_mesta_u_svakom_redu"]:<20}")

#3. tacka --> pregled programa treninga

def pregled_programa(recnik):
    print(f"\n{"=" * 4} {" Pregled programa "} {"=" * 4}")

    print(f"\n| {"naziv programa":<20} | {"vrsta":<20} | {"trajanje":<20} | {"instruktori":<20} | {"opis":<20} | {"paket":<20}")
    print("-" * 120)

    for pom in recnik.values():
       print(f"| {pom["naziv_programa"]:<20} | {pom["vrsta"]:<20} | {pom["trajanje"]:<20} | {pom["instruktori"]:<20} | {pom["opis"]:<20} | {pom["paket"]:<20}")

#pregled termina

def pregled_termina(recnik):
    print(f"\n{"=" * 4} Pregled termina {"=" * 4}")

    pom = False

    for sifra_termina, pom in recnik.items():
        datum_odrzavanja = pom["datum_odrzavanja"]

        if buduci_termin(datum_odrzavanja):
            pom = True
            break

    if pom:
        print(f"\n| {"sifra termina": <20} | {"datum odrzavanja": <20} | {"sifra sale": <20} | {"pocetak": <20}"
              f" | {"kraj": <20} | {"dani": <20} | {"naziv programa": <20}")
        print("-" * 140)

        for pom in recnik.values():
            datum_odrzavanja = pom["datum_odrzavanja"]
            if buduci_termin(datum_odrzavanja):
                print(f"| {pom["sifra_termina"]:<20} | {pom["datum_odrzavanja"].strftime("%Y-%m-%d"):<20} | {pom["sifra_sale"]:<20} | {pom["pocetak"].strftime("%H:%M"):<20}"
                      f" | {pom["kraj"].strftime("%H:%M"):<20} | {pom["dani"]:<20} | {pom["naziv_programa"]:<20}")
    else:
        print("\nNe postoji")

def buduci_termin(datum_odrzavanja):
    if datum_odrzavanja>=datetime.date.today():
        return True
    else:
        return False

#pregled rezervacija

def pregled_rezervacija(recnik):
    print(f"\n{"=" * 4} Pregled rezervacija {"=" * 4}")

    print(f"\n{"id rezervacije": <20} | {"korisnicko ime": <20} | {"sifra termina": <20} | {"oznaka mesta": <20} | {"datum rezervacije": <20} | {"instruktor": <20}")
    print("-" * 120)

    for kljuc, pom in recnik.items():
        print(f"{kljuc:<20} | {pom["korisnicko_ime"]:<20} | {pom["sifra_termina"]:<20} "
              f"| {pom["oznaka_mesta"]:<20} | {pom["datum_rezervacije"].strftime("%Y-%m-%d"):<20} | {pom["instruktor"]:<20}")