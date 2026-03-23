#Este codigo importa todo lo que se pueda importarse del paquete y es usado para generar un espectro Compton ideal y ubicar el borde Compton 
#Se cargan las dependencias
import numpy as np
import matplotlib.pyplot as plt  
#se importan todas las herramientas del paquete 
from caracterizacion_nuclear_compton.cinematica_foton_electron import( energia_foton_disperso, energia_cinetica_electron , energia_cinetica_maxima_electron)
#(E_gamma, angulo_disperso), (E_gamma, angulo_disperso), (E_gamma). estos últimos parentesis se refiere a las variables que ocupa cada herramienta tespectivamente para 
#funcionar y se emplean del siguiente modo "objeto=herramienta(variable1, variable2,...)"
from caracterizacion_nuclear_compton.espectro_compton_ideal import (espectro_compton_ideal) #(E_gamma)
#Se define la energía(en KeV) inicial del fotón gamma que se  quiere caracterizar
E_gamma = 346
#para  calcular la energia del foton disperso y la energia cinetica para un angulo especifico hacemos 
###	angulo_dispersion_especifico =np.pi/3
###	e_f_d=energia_foton_disperso(E_gamma, angulo_dispersion_especifico)
###	e_c_e = energia_cinetica_electron(E_gamma, angulo_dispersion_especifico)
#para calcular la energía cinética máxima del electrón(borde Compton), se define un nombre y se llama a la herramienta del paquete seguido de la variable que ocupa 
borde_compton = energia_cinetica_maxima_electron(E_gamma)
print ("Energía cinética máxima del electrón disperso")
print (borde_compton, "KeV")
#GNEERAMOS EL ESPECTRO COMPTON IDEAL 
angulo_dispersion, k_e = espectro_compton_ideal(E_gamma) #siendo k_e la energia cinetica que adquiere el electron
plt.plot(angulo_dispersion, k_e)
plt.axhline(energia_cinetica_maxima_electron(E_gamma), linestyle="--")
plt.xlabel("Ángulo de dispersión (rad)")
plt.ylabel("Energía cinética del electrón (KeV)")
plt.title("ESPECTRO IDEAL COMPTON FOTÓN-ELECTRÓN PARA Xenon-131 ")
plt.show()
