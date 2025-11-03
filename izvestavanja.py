import podaci

#pregled broj rezervacija po instruktoru

def pregled_broja(recnik, s):
    print(f"\n{"=" * 4} Pregled izvestaja {"=" * 4}")

    print(f"\n{s: <20} | {"broj": <20}")
    print("-" * 40)

    for kljuc, pom in recnik.items():
        print(f"{kljuc:<20} | {pom:<20}")

#cuvanje izvestaja broja u fajl

def sacuvaj_izvestaje_broja_u_fajl(recnik):
    file = open(podaci.putanja_izvestavanja, "w")

    for kljuc, pom in recnik.items():
        pom1 = "{}|{}\n".format(kljuc, pom)
        file.write(pom1)

    file.close()

#pregled rezervacija

def pregled_rezervacija(recnik):
    print(f"\n{"=" * 4} Pregled izvestaja {"=" * 4}")

    print(f"\n{"id rezervacije": <20} | {"korisnicko ime": <20} | {"sifra termina": <20} | {"oznaka mesta": <20} | {"datum rezervacije": <20}")
    print("-" * 100)

    for kljuc, pom in recnik.items():
        print(f"{kljuc:<20} | {pom["korisnicko_ime"]:<20} | {pom["sifra_termina"]:<20} "
              f"| {pom["oznaka_mesta"]:<20} | {pom["datum_rezervacije"].strftime("%Y-%m-%d"):<20}")

#cuvanje izvestaja rezervacija u fajl

def sacuvaj_izvestaje_rezervacija_u_fajl():
    file = open(podaci.putanja_izvestavanja, "w")

    for pom in podaci.pretrazeni_rezervacije.values():
        pom1 = "{}|{}|{}|{}\n".format(pom["korisnicko_ime"], pom["sifra_termina"], pom["oznaka_mesta"],
        pom["datum_rezervacije"].strftime("%Y-%m-%d"))
        file.write(pom1)

    file.close()