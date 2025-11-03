import podaci

#cuvanje registrovanih u fajl

def sacuvaj_registrovane_u_fajl():
    file = open(podaci.putanja_registrovanih, "w", encoding="utf-8")

    for pom in podaci.registrovani.values():
        pom1 = "{}|{}|{}|{}|{}|{}|{}|{}|{}|{}\n".format(pom["korisnicko_ime"], pom["lozinka"], pom["ime"],
        pom["prezime"], pom["uloga"], pom["status"],
        pom["paket"], pom["datum_registracije"].strftime("%Y-%m-%d"), pom["pocetak_aktivnosti"], pom["kraj_aktivnosti"])
        file.write(pom1)

    file.close()

#cuvanje treninga u fajl

def sacuvaj_treninge_u_fajl():
    file = open(podaci.putanja_treninga, "w", encoding="utf-8")

    for pom in podaci.treninzi.values():
        pom1 = "{}|{}|{}|{}|{}|{}\n".format(pom["sifra_treninga"], pom["sifra_sale"], pom["pocetak"].strftime("%H:%M"),
        pom["kraj"].strftime("%H:%M"), pom["dani"], pom["naziv_programa"])
        file.write(pom1)

    file.close()

#cuvanje sala u fajl

def sacuvaj_sale_u_fajl():
    file = open(podaci.putanja_sala, "w", encoding="utf-8")

    for pom in podaci.sale.values():
        pom1 = "{}|{}|{}|{}\n".format(pom["sifra_sale"], pom["naziv"], pom["broj_redova"],
        pom["oznaka_mesta_u_svakom_redu"])
        file.write(pom1)

    file.close()

#cuvanje programa u fajl

def sacuvaj_programe_u_fajl():
    file = open(podaci.putanja_programa, "w", encoding="utf-8")

    for pom in podaci.programi.values():
        pom1 = "{}|{}|{}|{}|{}|{}\n".format(pom["naziv_programa"], pom["vrsta"], pom["trajanje"],
        pom["instruktori"], pom["opis"], pom["paket"])
        file.write(pom1)

    file.close()

#cuvanje termina u fajl

def sacuvaj_termine_u_fajl():
    file = open(podaci.putanja_termina, "w", encoding="utf-8")

    for pom in podaci.termini.values():
        pom1 = "{}|{}|{}|{}|{}|{}|{}\n".format(pom["sifra_termina"], pom["datum_odrzavanja"].strftime("%Y-%m-%d"),
                                               pom["sifra_sale"], pom["pocetak"].strftime("%H:%M"), pom["kraj"].strftime("%H:%M"), pom["dani"], pom["naziv_programa"])
        file.write(pom1)

    file.close()

#cuvanje rezervacija u fajl

def sacuvaj_rezervacije_u_fajl():
    file = open(podaci.putanja_rezervacija, "w", encoding="utf-8")

    for pom in podaci.rezervacije.values():
        pom1 = "{}|{}|{}|{}|{}\n".format(pom["korisnicko_ime"], pom["sifra_termina"], pom["oznaka_mesta"],
        pom["datum_rezervacije"].strftime("%Y-%m-%d"), pom["instruktor"])
        file.write(pom1)

    file.close()