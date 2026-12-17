from Onnitleja import *

#saada_kiri("skvnik@ttrk.tln.edu.ee", "Palju õnne!")
saajad=[]
soovid=[]
soovid=kogu_soovid()
print(soovid)
saajad=kogu_saajad()
print(saajad)
soov=genereeri_juhuslik_soov(soovid)
print(f"Juhuslik soov: {soov}")