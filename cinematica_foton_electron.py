import numpy as np #cargamos la libreria fundamental en python para calculo numerico y cientifico 
from .constantes_fisicas import m_e #esta es la forma de llamar funciones entre los codigos fuente
def energia_foton_disperso(E_gamma, angulo_dispersion): #esta es la forma de definir una rutina
	"""
	ENERRGIA DEL FOTON DISPERSADO (MeV)  
	"""
	E_gamma_disperso = E_gamma / (1 + (E_gamma/m_e)*(1-np.cos(angulo_dispersion))) #se define el proceso que debe realizarse en la rutina
	return E_gamma_disperso #se especifica lo que la rutina debe regresar
def energia_cinetica_electron(E_gamma, angulo_dispersion):
	"""
	ENERGIA CINETICA DEL ELECTRON  (MeV)
	"""
	E_gamma_disperso = energia_foton_disperso(E_gamma, angulo_dispersion)
	K_e = E_gamma - E_gamma_disperso
	return K_e
def energia_cinetica_maxima_electron(E_gamma):
	"""
	ENERGIA MAXIMA DEL ELECTRON (borde Compton)
	"""
	k_e_M = E_gamma*(1-1/(1+(2*E_gamma/m_e)))
	return k_e_M
