#Caracterizacón Nuclear Compton
Paquete en Python para la **Caracterizacón nuclear de elementos radioactivos mediante el efecto Compton de la interacción emisión_gamma-electrón**
Considera la cinemática relativísta de la dispersión Compton de un fotón de alta energía(radiación gamma) con un electrón que no posee momento.
Estima la energía del fotón dispersado, la energía cinética  que adquiere el electrón en la interacción y genera un espectro ideal del ángulo de dispersión 
contra la energía cinética adquirida por el electrón en su interacción con el  fotón. Todo esto lo hace en función de la energía con la que llega el fotón.
El objetivo del paquete es dar una estimación ideal del borde Compton para caracterizar la energía cinética máxima  que adquiere un electrón en la intección con un fotón
de energía característica que proviene del decaimiento del estado exitado de algún isitopo que resulta de la desintegración alfa o beta de un nucleo radio activo.


La caracterización de la energía cinética máxima nos brindaría una forma de estimar de manera indirecta si en el ambiente hay nucleos radioactivos desintegrandose,
mediante el estdio del moviento de los electrones que interactuan con la radiación gamma que produce el decaimiento de estados exitados de isotopos que resultan
 de las desintegraciones de los núcleos radioactivos. Así como la energía que posse el fotón que se emite al decaer al estado fundamental, es una huella del núcleo 
que lo emite, también lo es la energía cinética máxima que puede adquierir un electrón en la interacción con dicho fóton.


##Modo de uso sin instalación(desde un .zip)
1. Descargar y descomprimir el .zip
2. Posicionarse en la carpeta raíz y crear una carpeta nueva "Ejercicios"
3. Cargar el codigo "prueba.py" a la carperta "Ejercicios"
4. Desde la carpeta raíz se ejecuta
```bash
python -m Ejercicios.prueba
#para correr el ejemplo de uso que se encuentra en la carpeta "ejemplo"se procede de forma analoga 
#la carpeta "Ejemplo" se encuentra en la carpeta raíz, el archivo que contiene es ejemplo_uso.py
#desde la carpeta raíz se ejecuta 
python -m Ejemplo.ejemplo_uso
 
