import validacija
import podaci
import recnici
import pregled
import neregistrovani
import clan
import instruktor
import administrator

def pocetni_meni():
    print(f"\n{"=" * 4}{" Pocetni meni "}{"=" * 4}")
    print("\n1. Prijava")
    print("2. Registracija")
    print("3. Pregled programa")
    print("4. Pretraga programa")
    print("5. Pretraga termina")
    print("0. Izlazak iz programa")

    pom = validacija.validacija_radnje(5)
    indikator = True

    if pom == 1:
        neregistrovani.prijava()
    elif pom == 2:
        neregistrovani.registracija()
    elif pom == 3:
        pregled.pregled_programa(podaci.programi)
    elif pom == 4:
        neregistrovani.pretraga_programa()
    elif pom == 5:
        neregistrovani.pretraga_termina(podaci.termini)
    elif pom == 0:
        pom = validacija.validacija_da_li("\nDa li zelite da izadjete iz aplikacije (da/ne): ")

        if pom == "da":
            indikator=False

    if indikator:
        pocetni_meni()
    else:
        print("\nHvala na poseti")

#uloga

def uloga(korisnicko_ime):
    if podaci.registrovani[korisnicko_ime]["uloga"] == "clan":
        meni_clana(korisnicko_ime)
    elif podaci.registrovani[korisnicko_ime]["uloga"] == "instruktor":
        meni_instruktora(korisnicko_ime)
    elif podaci.registrovani[korisnicko_ime]["uloga"] == "administrator":
        meni_administratora(korisnicko_ime)

#meni clana

def meni_clana(korisnicko_ime):
    print(f"\n{"=" * 4}{" Meni clana "}{"=" * 4}")
    print("\n1. Pregled programa")
    print("2. Pretraga programa")
    print("3. Pretraga termina")
    print("4. Rezervacije mesta")
    print("5. Pregled rezervisanih mesta")
    print("6. Ponistavanje rezervisanih mesta")
    print("0. Odjava sa sistema")

    pom = validacija.validacija_radnje(6)
    indikator = True

    if pom == 1:
        pregled.pregled_programa(podaci.programi)
    elif pom == 2:
        neregistrovani.pretraga_programa()
    elif pom == 3:
        neregistrovani.pretraga_termina(podaci.termini)
    elif pom == 4:
        clan.rezervacija_mesta_clana(korisnicko_ime)
    elif pom == 5:
        clan.pregled_rezervacije_clana(korisnicko_ime, podaci.rezervacije)
    elif pom == 6:
        clan.ponistavanje_rezervacije_mesta(korisnicko_ime)
    elif pom == 0:
        pom = validacija.validacija_da_li("\nDa li zelite da se odjavite sa sistema (da/ne): ")

        if pom == "da":
            indikator = False

    if indikator:
        meni_clana(korisnicko_ime)
    else:
        print("\nUspesno ste se odjavili")

#meni instruktora

def meni_instruktora(korisnicko_ime):
    print(f"\n{"=" * 4}{" Meni instruktora "}{"=" * 4}")
    print("\n1. Pregled programa")
    print("2. Pretraga programa")
    print("3. Pretraga termina")
    print("4. Rezervacije mesta")
    print("5. Pregled rezervisanih mesta")
    print("6. Ponistavanje rezervisanih mesta")
    print("7. Pretraga rezervisanih mesta")
    print("8. Aktivacija statusa clana")
    print("9. Aktivacija premium paketa clanstva")
    print("10. Izmena rezervacije mesta")
    print("0. Odjava sa sistema")

    pom = validacija.validacija_radnje(10)
    indikator = True

    if pom == 1:
        pregled.pregled_programa(podaci.programi)
    elif pom == 2:
        neregistrovani.pretraga_programa()
    elif pom == 3:
        neregistrovani.pretraga_termina(podaci.termini)
    elif pom == 4:
        instruktor.rezervacija_mesta_instruktora(korisnicko_ime)
    elif pom == 5:
        instruktor.pregled_rezervacije_instruktora(korisnicko_ime,podaci.rezervacije)
    elif pom == 6:
        instruktor.ponistavanje_rezervacije_mesta_instuktora(korisnicko_ime)
    elif pom == 7:
        instruktor.pretraga_rezervacija(korisnicko_ime)
    elif pom == 8:
        instruktor.aktivacija_statusa_clana()
    elif pom == 9:
        instruktor.aktivacija_premium_paketa_clana()
    elif pom == 10:
        instruktor.izmena_rezervacije(korisnicko_ime)
    elif pom == 0:
        pom = validacija.validacija_da_li("\nDa li zelite da se odjavite sa sistema (da/ne): ")

        if pom == "da":
            indikator = False

    if indikator:
        meni_instruktora(korisnicko_ime)
    else:
        print("\nUspesno ste se odjavili")

#meni administratora

def meni_administratora(korisnicko_ime):
    print(f"\n{"=" * 4}{" Meni administratora "}{"=" * 4}")
    print("\n1. Pregled programa")
    print("2. Pretraga programa")
    print("3. Pretraga termina")
    print("4. Registracije instruktora/administratora")
    print("5. Izvestavanje")
    print("6. Mesecna nagrada lojalnosti")
    print("7. Upravljenje programima")
    print("8. Upravljenje treninzima")
    print("0. Odjava sa sistema")

    pom = validacija.validacija_radnje(8)
    indikator = True

    if pom == 1:
        pregled.pregled_programa(podaci.programi)
    elif pom == 2:
        neregistrovani.pretraga_programa()
    elif pom == 3:
        neregistrovani.pretraga_termina(podaci.termini)
    elif pom == 4:
        administrator.registracija_novih_instruktora_administratora()
    elif pom == 5:
        administrator.izvestavanje()
    elif pom == 6:
        administrator.mesecna_nagrada_lojalnosti()
    elif pom == 7:
        administrator.upravljenje_programima()
    elif pom == 8:
        administrator.upravljenje_treninzima()
    elif pom == 0:
        pom = validacija.validacija_da_li("\nDa li zelite da se odjavite sa sistema (da/ne): ")

        if pom == "da":
            indikator = False

    if indikator:
        meni_administratora(korisnicko_ime)
    else:
        print("\nUspesno ste se odjavili")

if __name__ == '__main__':
    recnici.ucitaj_registrovane()
    instruktor.datum_isteka_aktivnosti()
    pocetni_meni()