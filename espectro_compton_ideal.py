import numpy as np
from .cinematica_foton_electron import energia_cinetica_electron #esta es la forma de importar procesos entre los codigos fuente
def espectro_compton_ideal(E_gamma, n=1000): #en este caso n ya se esta definiendo de forma interna de  modo que esta rutina va a pedir como entreda solo a  E_gamma
	"""
	Espectro Compton ideal 

	"""
	angulo_dispersion = np.linspace(0, np.pi,n) #esto recorre el intervalo de 0 a pi en 1000 pasos
	k_e = energia_cinetica_electron(E_gamma, angulo_dispersion)
	return angulo_dispersion, k_e

