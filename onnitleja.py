from random import *
import smtplib
from email.message import EmailMessage
saajad=["skvnik@ttrk.tln.edu.ee"]
soovid=["Palju Õnne!"]

#A · Andmed ja nende kogumine
def kogu_soovid()->list:
    """Funktsioon küsib, mitu lisada, ja lisab soovid tsüklis loendise soovid"""
    n=int(input("Mitu soovid lisada? "))
    for i in range(n):
        soov = input(f"sisesta soov {i+1}: ")
        soovid.append(soov)
    return soovid

def kogu_saajas()->list:
    """Funktsioon küsib, mitu lisada, ja lisab saajat tsüklis loendise saajad"""
    #siia tuleb sinu kood
    return saajad

#B · Õnnitluste koostamine
def genereeri_juhuslik_soov(soovid:list) ->str:
    """Funktsioon valib juhusliku soovi loendist soovid ja tagastab selle"""
    #siia tuleb sinu kood

    return soov
def koosta_onnitlused(valitud_saajad=None)->list:
    """Funktsioon koostab õnnitlused valitud saajatele.
    kui argument on None, kasuta kõiki aadresse loendist saajad.
    Iga saaja jaoks tee sõne kujul "saaja@mail.ee: soov".
    Tagasta õnnitluste loend."""

    return onnitlused

#C · E-kirja saatmine
def saada_kiri(saaja, sisu):
    """Saadab saajale e-kirja. Tagastab True, kui kiri läks teele, muidu False."""
    saatja = "skvnik@ttrk.tln.edu.ee"
    parool = input("Sisesta rakenduse parool: ")                      # rakenduse parool – ÄRA pane seda GitHubi!
    kiri = EmailMessage()
    kiri["Subject"] = "Häid jõule!"
    kiri["From"] = saatja
    kiri["To"] = saaja
    kiri.set_content(sisu)
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 587) as server:
            server.login(saatja, parool)
            server.send_message(kiri)
        return True
    except (smtplib.SMTPException, OSError) as viga:
        print("Kirja ei saanud saata:", viga)
        return False