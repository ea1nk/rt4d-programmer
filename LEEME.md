# RT4D Programmer

**[English → README.md](README.md)**

> **Este proyecto es un fork** de [F4JCF/rt4d-programmer](https://github.com/F4JCF/rt4d-programmer), de Jean-Marie Bouthors (F4JCF), autor del programa original. Es una obra derivada, mantenida aquí por **EA1NK - Shawn** ([ea1nk](https://github.com/ea1nk)). **A partir de la versión 1.0 se desarrolla de forma independiente: no se enviarán más cambios al repositorio original**, y la búsqueda de actualizaciones del programa sigue las versiones de *este* repositorio.
>
> Cambios de este fork: interfaz multilingüe (francés, inglés, español, italiano y alemán) con menú de **idioma**, README en inglés, compilación para **macOS** (`.app` con firma ad hoc) y puertos `/dev/cu.*`, los menús propios de la radio siempre en inglés (el idioma por defecto del firmware) y un actualizador que apunta a este repositorio. Se conservan el copyright y la licencia originales (ver [Licencia](#licencia-y-componentes-de-terceros)).

![Pestaña Canales](docs/screenshots/es/channels.png)

Este programa programa la radio portátil **Radtel RT-4D** en **Windows, Linux y macOS**. Reconoce automáticamente los firmwares:

- el **firmware oficial de Radtel**, desde la V3.18 (probado con la V3.22; la V3.25 usa la misma organización de memoria). Los datos se leen y se escriben exactamente como lo hace el software oficial de Radtel (CPS V2.07);
- el **firmware oficial antiguo de Radtel** (V3.17 y anteriores, probado con la V3.14): lectura y escritura con la misma secuencia que el software Radtel CPS V1.19. Tras una actualización de firmware, *Archivo > Importar un codeplug de un firmware antiguo* también convierte un codeplug antiguo al formato nuevo;
- el firmware comunitario **REFW** de Dual Tachyon, desde la beta 41.

## Funciones

- **Leer y escribir el codeplug** por el cable USB:
  - canales analógicos (FM/AM/SSB) y canales digitales DMR;
  - contactos DMR;
  - grupos RX;
  - zonas, con la elección de los canales que se escanean;
  - ID y nombre de la radio.
- **Copia de seguridad automática**: antes de cada escritura el programa relee la radio y guarda su contenido en un archivo `.4rdmf`.
- **Ajustes de teclas** (firmware oficial): acción de las teclas laterales, de la tecla de alarma y de las pulsaciones largas de las teclas 0 a 9, entre las 41 funciones que ofrece Radtel.
- **Menú de inicio** (firmware oficial): mensaje de bienvenida y su posición, logo, pitido, modo de trabajo y zona de los canales A/B al encender, visualización (nombre, frecuencia o canal), brillo, retroiluminación, contraste, sonidos e indicadores.
- **Ajustes de radio** (firmware oficial y firmware F4JCF): los ajustes de los menús Settings, Analog y Digital de la radio (doble escucha, paso, sin repetidor, ahorro de energía, escaneo, tipo de alarma, squelch, pitidos, ganancias de micrófono y altavoz, DTMF, VOX, reducción de ruido DMR…), con las mismas opciones que en la radio y el número de entrada del menú. Los menús propios de la radio se muestran siempre en inglés.
- **Códigos DTMF** (firmware oficial y firmware F4JCF): lista DTMF-01 a DTMF-16 (códigos enviados al inicio o al final de la emisión, según «DTMF choice») y los 4 códigos de control remoto (bloqueo, kill, reactivación, 4.º comando), de 15 caracteres como máximo entre 0-9, A-D, *, #. Se guardan en los ajustes de la radio (byte 522, 20 registros de 16 bytes: 15 caracteres y la longitud).
- **Ajustes de modos F4JCF** (Radio → Ajustes de modos F4JCF, firmware F4JCF15 o posterior): canales de las teclas 1 a 4 del modo SATER, valores iniciales de la baliza de ejercicio (indicativo, intervalo, tono largo, tono, número) y periodo del recordatorio de indicativo (o desactivado). Se guardan junto al logo de inicio (2.º KB del sector 0x100000, región 0x9A); el logo se relee y se reescribe sin cambios, el sector original se guarda antes de escribir y después se relee y se compara. La radio los lee al encender; si faltan o están dañados, conserva los valores originales.
- **Logo de inicio** (Radio → Logo de inicio): imagen de 128 × 64 puntos que se muestra al encender. Abra una imagen (PNG, JPG, BMP…) convertida a blanco y negro (colocación, contraste, tramado, inversión), texto opcional, vista previa a escala de pantalla, guardado como PNG o .bin. El logo original se guarda antes de escribir y se conservan los ajustes de modos F4JCF almacenados a su lado.
- **Calibración de la radio** (Radio → Calibración del equipo): consulta de las tablas de fábrica (polarización del amplificador de emisión en potencia alta y baja, squelch ancho y estrecho, cada 5 MHz). La modificación está bloqueada: el operador debe indicar su indicativo, copiar una frase de confirmación y marcar el aviso, y volver a copiarla antes de escribir. Solo se pueden modificar las bandas VHF 136-174 y UHF 400-480 MHz y estas 6 tablas, con una desviación limitada respecto al original. La calibración de la radio y su copia de seguridad se guardan en el ordenador antes de cada escritura, la calibración escrita se relee y se compara, cada operación queda registrada en `journal-calibration.txt` y «Restaurar una calibración guardada» recupera la original.
- **Límites de frecuencia** (firmware oficial): los 4 rangos de la radio, para prohibir la emisión en ciertas frecuencias. Un botón limita la emisión a las bandas de radioaficionado 144-146 y 430-440 MHz. La pestaña señala los canales que ya no podrán emitir. Por defecto la radio puede emitir de 18 a 1000 MHz (salvo 108-136 MHz, siempre rechazado).
- **Pestaña «Libreta DMR»**: botón para actualizar la lista de RadioID.net (se guarda en el PC), búsqueda, selección de países y envío a la radio, que muestra el indicativo y el nombre de los corresponsales.
- **Copia en Nextcloud** (Archivo → Copia en Nextcloud), como en CAT Pilot: la carpeta de copias, el codeplug abierto y los ajustes (sin la contraseña) se envían a su Nextcloud, u otro servidor WebDAV, una vez al día y después de cada copia nueva. Solo se envían los archivos nuevos y no se borra nada en el servidor.
- **Copia completa de la flash** (4 MB) y **restauración**. Por defecto se conserva la calibración. La restauración usa el mapa de memoria del firmware que hay en la radio (REFW u oficial de Radtel) y rechaza una copia de otro firmware.
- **Fuente con acentos** (firmware oficial): 7 caracteres no utilizados de la fuente de la radio pasan a ser é è ê à ç î É, para el firmware traducido al francés con acentos. La fuente anterior se guarda antes de escribir y la escrita se relee. La opción **Acentos en los nombres** permite entonces escribir é è ê à ç î É en los nombres de canales, zonas, contactos y grupos.
- **Flasheo de firmware** para actualizar la radio o volver a una versión anterior. Acepta directamente el paquete oficial de Radtel (el «RT-4D Upgrade Vx_xx_xxxxxx.zip» o el .exe que contiene): el firmware se extrae sin ejecutar la herramienta de Radtel y se flashea con el mismo procedimiento. También se acepta un archivo `.bin` (REFW, firmware F4JCF…). La **biblioteca de firmwares** (carpeta `firmwares` de las copias) guarda las versiones disponibles; cada una se identifica con su huella SHA-256 (versiones F4JCF conocidas) y se comprueba antes de flashear (tamaño de una imagen F4JCF, vectores de arranque). La ventana muestra la fecha de la última copia completa y el último firmware flasheado, y cada flasheo queda anotado en `journal-firmware.txt`.
- **Triangulación SATER** (Herramientas → Triangulación SATER): introduzca los registros del modo SATER del firmware F4JCF (posición en grados decimales o locator, acimut); calcula el punto donde se cruzan las marcaciones (mínimos cuadrados, con la distancia a cada estación y el error medio), mapa con fondo OpenStreetMap opcional, declinación magnética y exportación KML (Google Earth) y CSV.
- **Importación de un plan de frecuencias** (Archivo → Importar un plan de frecuencias): exportación de CHIRP, lista de repetidores u hoja de cálculo en CSV (columnas reconocidas en francés o inglés: Frequency, Name, TX, Offset, Subtone, Mode, Power…) o texto simple («145.500 S20»). Vista previa antes de añadir, canales colocados en ranuras libres desde un número elegido, creación opcional de una zona, duplicados omitidos y canales fuera de las bandas de radioaficionado puestos en «Solo RX».
- **Importación y exportación CSV** de canales y contactos. El separador «;» se abre directamente en Excel o LibreOffice.
- Archivos: `.rt4d` para el firmware oficial, `.4rdmf` (compatible con RT4D Editor) para REFW. También se puede abrir una copia `.bin` completa para ver su contenido.

## Capturas de pantalla

| Ajustes de radio (los menús propios de la radio, en inglés) | Menú de inicio |
|---|---|
| ![Ajustes de radio](docs/screenshots/es/radio.png) | ![Menú de inicio](docs/screenshots/es/startup.png) |

Las capturas usan datos de demostración genéricos.

## Instalación

En la página **Releases** del repositorio:

- Windows: `RT4D-Programmer-Setup-x.y.z.exe` instala el programa en su perfil (sin derechos de administrador), con un acceso directo. También puede ejecutar `RT4D-Programmer.exe` directamente. Si SmartScreen muestra un aviso, pulse «Más información» y después «Ejecutar de todas formas».
- Linux: descomprima `RT4D-Programmer-Linux.zip` y ejecute `sh install.sh`. El programa se copia en `~/.local/bin`, con su icono en el menú de aplicaciones y en el escritorio. También puede ejecutar `RT4D-Programmer-Linux` directamente (hágalo ejecutable): el icono y la entrada de menú se añaden entonces en el primer arranque. Puede ser necesario ejecutar una vez:
  ```
  sudo usermod -aG dialout $USER      # acceso al puerto serie (cierre sesión y vuelva a entrar)
  sudo apt install libxcb-cursor0     # necesario para la interfaz Qt en algunas distribuciones
  ```

- macOS: descomprima `RT4D-Programmer-macOS.zip` y mueva `RT4D-Programmer.app` a Aplicaciones. La aplicación no está firmada por Apple (solo con firma ad hoc), así que la primera vez use clic derecho → **Abrir** → Abrir, o ejecute una vez `xattr -cr RT4D-Programmer.app`. En macOS las actualizaciones no se instalan automáticamente: el menú Actualización abre la página de descarga.

El cable USB de la RT-4D crea un puerto COM (Windows), `/dev/ttyUSB0` / `/dev/ttyACM0` (Linux) o `/dev/cu.usbserial-*` / `/dev/cu.usbmodem*` (macOS).

Las actualizaciones funcionan como en CAT Pilot: al arrancar, una ventana ofrece «Actualizar ahora», «Más tarde» o «Ignorar esta versión». El menú **Actualización** se pone naranja mientras hay una versión esperando (comprobación discreta cada 6 horas). El nuevo ejecutable se descarga, se comprueba con su huella SHA-256 y sustituye al antiguo al cerrar el programa, que se reinicia solo. Las versiones se buscan en [este repositorio](https://github.com/ea1nk/rt4d-programmer/releases).

## Uso

1. Encienda la radio **normalmente**, con el cable conectado, y elija el puerto.
2. **Radio → Probar la conexión**: el programa muestra el firmware detectado.
3. **Radio → Leer la radio** y después edite canales, contactos, grupos RX y zonas.
4. **Archivo → Guardar** para conservar una copia y después **Radio → Escribir en la radio**.

### Cambiar de firmware

1. **Radio → Copia completa de la flash** (unos 6 minutos): guarde bien este archivo.
   Para una copia de **toda** la memoria (16 MB, unos 25 minutos, solo lectura): **Radio → Copia de toda la memoria**. El archivo de 16 MB también sirve para Restaurar y para la fuente (sus primeros 4 MB).
2. **Firmware → Flashear un firmware** y elija el `.bin`.
3. Apague la radio. **Mantenga pulsado el PTT** y enciéndala de nuevo: la pantalla permanece apagada (modo bootloader).
4. Pulse «Flashear» y no desconecte nada hasta el final; después reinicie la radio con normalidad.

Límites:

- solo se flashea el firmware principal (MCU), no el del chip DMR;
- el chip DMR y la tabla Unicode (SMS) se actualizan con las herramientas separadas del paquete de Radtel;
- tras cambiar de versión REFW, vuelva a leer la radio antes de escribir, porque la organización de la memoria puede cambiar de una beta a otra.

## Seguridad

- La escritura del codeplug está **bloqueada** si no se reconoce el formato de la radio o si no coincide con el codeplug abierto.
- Con el firmware oficial, la secuencia de escritura es la del software de Radtel: se relee de la radio la contraseña y el final de los ajustes y después se escriben todas las regiones en el mismo orden.
- Los bytes desconocidos de los registros se conservan tal como se leyeron.
- La calibración nunca se escribe sin la validación del operador (indicativo y frase copiados dos veces). Modifíquela solo con un vatímetro y una carga fantasma.
- Este programa se ofrece **sin ninguna garantía**. Haga copias de seguridad.

## Desarrollo

```
pip install -r requirements.txt pytest
python -m pytest tests        # pruebas con una radio simulada
python main.py
```

### Idiomas

La interfaz está disponible en francés, inglés, español, italiano y alemán (menú **Ayuda → Langue / Language**, se aplica al reiniciar; por defecto, el idioma del sistema). Cada idioma es un archivo JSON en `rt4dprog/lang/` (`{"_name": "Español", "strings": {"texte français": "traducción"}}`): el francés es la clave y un texto ausente se queda en francés.

Para añadir un idioma: copie `rt4dprog/lang/en.json` a `xx.json`, traduzca los valores y cambie `_name`; aparece solo en el menú. En el código, cada texto mostrado se escribe `tr("texte français")` (`N_("…")` para datos traducidos al mostrarlos). `python tools/i18n_keys.py` lista los textos que faltan (`--update` los añade a cada archivo, para traducirlos). Los archivos CSV (canales, contactos) conservan claves en francés para que sean intercambiables entre idiomas; los menús propios de la radio (pestañas Ajustes de radio, Ajustes de teclas y Menú de inicio) se muestran siempre en inglés, sea cual sea el idioma de la interfaz, porque el inglés es el idioma por defecto del firmware.

Los ejecutables los compila GitHub Actions (`.github/workflows/build.yml`) en cada push a `main`. La publicación es automática: cuando cambia el número de versión de `rt4dprog/__init__.py`, se crean la etiqueta `vX.Y.Z` y la release con los zips de Windows, Linux y macOS.

## Licencia y componentes de terceros

RT4D Programmer es software libre, distribuido bajo la **Licencia Pública General de GNU v3.0** (ver [LICENSE](LICENSE)). Es un fork del programa de F4JCF, cuyo aviso de copyright se conserva en [NOTICE](NOTICE); las modificaciones de este fork también se distribuyen bajo GPL v3. El programa se ofrece **sin ninguna garantía**.

| Componente | Uso | Licencia |
|---|---|---|
| [RT4D Programmer](https://github.com/F4JCF/rt4d-programmer) de F4JCF | Programa original en el que se basa este fork | GPL-3.0 |
| [RT-4D-SPIFlash-CLI](https://github.com/DualTachyon/rt-4d-spiflash-cli) y [radtel-rt-4d-flasher-cli](https://github.com/DualTachyon/radtel-rt-4d-flasher-cli) de Dual Tachyon | Protocolo serie, reescrito en Python (ver `rt4dprog/protocol.py`) | Apache-2.0, © 2025 Dual Tachyon |
| [Qt for Python (PySide6)](https://doc.qt.io/qtforpython-6/) | Interfaz de usuario; incluido en los ejecutables | LGPL-3.0 (Qt también está disponible con GPL-3.0 y con licencia comercial) |
| [pyserial](https://github.com/pyserial/pyserial) | Acceso al puerto serie | BSD-3-Clause |
| [certifi](https://github.com/certifi/python-certifi) | Certificados HTTPS (actualizaciones, descargas) | MPL-2.0 |
| [PyInstaller](https://pyinstaller.org) | Herramienta para generar los ejecutables (no es una dependencia en tiempo de ejecución) | GPL-2.0-or-later con la excepción del bootloader, que permite distribuir los ejecutables con cualquier licencia |
| [Python](https://www.python.org) | Intérprete incluido en los ejecutables | Licencia PSF |
| Teselas de [OpenStreetMap](https://www.openstreetmap.org/copyright) | Mapa de fondo opcional de la triangulación SATER, descargado bajo demanda | Datos © colaboradores de OpenStreetMap (ODbL); ver la [política de uso de teselas](https://operations.osmfoundation.org/policies/tiles/) |
| [RadioID.net](https://radioid.net) | Datos de la libreta de direcciones DMR, descargados bajo demanda | Sujetos a las condiciones de uso de RadioID.net |

Notas:

- El mapa de memoria del firmware oficial de Radtel (V3.18+) se determinó, por interoperabilidad, analizando el software oficial *RT-4D CPS V2.07*; **no se usa ningún código suyo**. La organización del codeplug REFW sigue la documentación del proyecto [RT4D Editor](https://github.com/jcalado/rt4d-cps); no se copió ningún código.
- **Qt / LGPL**: los ejecutables incluyen PySide6 y Qt como bibliotecas dinámicas. Puede sustituirlas por su propia compilación; los fuentes están disponibles en [qt.io](https://www.qt.io/download-open-source) y [code.qt.io](https://code.qt.io/).
- *Radtel* y *RT-4D* son marcas de sus respectivos propietarios. Este programa no está afiliado ni respaldado por Radtel, Dual Tachyon ni el proyecto RT4D Editor.
- Texto completo de atribuciones: [NOTICE](NOTICE).
