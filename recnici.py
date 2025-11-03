import podaci
import datetime

#upisivanje registrovanih u recnik

def ucitaj_registrovane():
    file = open(podaci.putanja_registrovanih, encoding="utf-8")
    linije = file.readlines()

    for linija in linije:
        linija = linija.replace("\n", "")
        rec = linija.split("|")
        ubaci_registrovane_u_recnik(rec[0], rec[1], rec[2], rec[3], rec[4], rec[5], rec[6], rec[7], rec[8], rec[9])

    file.close()
    ucitaj_treninge()

def ubaci_registrovane_u_recnik(korisnicko_ime, lozinka, ime, prezime, uloga, status, paket, datum_registracije, pocetak_aktivnosti, kraj_aktivnosti):
    datum_registracije = datetime.datetime.strptime(datum_registracije,"%Y-%m-%d").date()

    pom = {"korisnicko_ime": korisnicko_ime, "lozinka": lozinka, "ime": ime, "prezime": prezime, "uloga": uloga,
           "status": status, "paket": paket, "datum_registracije": datum_registracije, "pocetak_aktivnosti":pocetak_aktivnosti, "kraj_aktivnosti":kraj_aktivnosti}
    podaci.registrovani[korisnicko_ime] = pom

#upisivanje treninga u recnik

def ucitaj_treninge():
    file = open(podaci.putanja_treninga, encoding="utf-8")
    linije = file.readlines()

    for linija in linije:
        linija = linija.replace("\n", "")
        rec = linija.split("|")
        ubaci_treninge_u_recnik(rec[0], rec[1], rec[2], rec[3], rec[4], rec[5])

    file.close()
    ucitaj_sale()

def ubaci_treninge_u_recnik(sifra_treninga, sifra_sale, pocetak, kraj, dani, naziv_programa):
    pocetak = datetime.datetime.strptime(pocetak, "%H:%M").time()
    kraj = datetime.datetime.strptime(kraj, "%H:%M").time()

    pom = {"sifra_treninga": sifra_treninga, "sifra_sale": sifra_sale, "pocetak": pocetak, "kraj": kraj, "dani": dani,
           "naziv_programa": naziv_programa}
    podaci.treninzi[sifra_treninga] = pom

#upisivanje sala u recnik

def ucitaj_sale():
    file = open(podaci.putanja_sala, encoding="utf-8")
    linije = file.readlines()

    for linija in linije:
        linija = linija.replace("\n", "")
        rec = linija.split("|")
        ubaci_sale_u_recnik(rec[0], rec[1], rec[2], rec[3])

    file.close()
    ucitaj_programe()

def ubaci_sale_u_recnik(sifra_sale, naziv, broj_redova, oznaka_mesta_u_svakom_redu):
    pom = {"sifra_sale": sifra_sale, "naziv": naziv, "broj_redova": broj_redova,
           "oznaka_mesta_u_svakom_redu": oznaka_mesta_u_svakom_redu}
    podaci.sale[sifra_sale] = pom

#upisivanje programa u recnik

def ucitaj_programe():
    file = open(podaci.putanja_programa, encoding="utf-8")
    linije = file.readlines()

    for linija in linije:
        linija = linija.replace("\n", "")
        rec = linija.split("|")
        ubaci_programe_u_recnik(rec[0], rec[1], rec[2], rec[3], rec[4], rec[5])

    file.close()
    ucitaj_termine()

def ubaci_programe_u_recnik(naziv_programa, vrsta, trajanje, instruktori, opis, paket):
    pom = {"naziv_programa": naziv_programa, "vrsta": vrsta, "trajanje": trajanje, "instruktori": instruktori, "opis": opis,
           "paket": paket}
    podaci.programi[naziv_programa] = pom

#upisivanje termina u recnik

def ucitaj_termine():
    file = open(podaci.putanja_termina, encoding="utf-8")
    linije = file.readlines()

    for linija in linije:
        linija = linija.replace("\n", "")
        rec = linija.split("|")
        ubaci_termine_u_recnik(rec[0], rec[1], rec[2], rec[3], rec[4], rec[5], rec[6])

    file.close()
    ucitaj_rezervacije()

def ubaci_termine_u_recnik(sifra_termina, datum_odrzavanja, sifra_sale, pocetak, kraj, dani, naziv_programa):
    datum_odrzavanja = datetime.datetime.strptime(datum_odrzavanja, "%Y-%m-%d").date()
    pocetak = datetime.datetime.strptime(pocetak, "%H:%M").time()
    kraj = datetime.datetime.strptime(kraj, "%H:%M").time()

    pom = ({"sifra_termina": sifra_termina, "datum_odrzavanja": datum_odrzavanja, "sifra_sale": sifra_sale
        , "pocetak": pocetak, "kraj": kraj, "dani": dani, "naziv_programa": naziv_programa})
    podaci.termini[sifra_termina] = pom

#upisivanje rezervisanih mesta u recnik

def ucitaj_rezervacije():
    file = open(podaci.putanja_rezervacija, encoding="utf-8")
    linije = file.readlines()
    id_rez = 0
    for linija in linije:
        linija = linija.replace("\n", "")
        rec = linija.split("|")
        ubaci_rezervacije_u_recnik(rec[0], rec[1], rec[2], rec[3], id_rez, rec[4])
        id_rez += 1

    file.close()

def ubaci_rezervacije_u_recnik(korisnicko_ime, sifra_termina, oznaka_mesta, datum_rezervacije, id_rez, instruktor):
    datum_rezervacije = datetime.datetime.strptime(datum_rezervacije, "%Y-%m-%d").date()

    pom = {"korisnicko_ime": korisnicko_ime, "sifra_termina": sifra_termina, "oznaka_mesta": oznaka_mesta,
           "datum_rezervacije": datum_rezervacije, "instruktor":instruktor}
    podaci.rezervacije[id_rez] = pom