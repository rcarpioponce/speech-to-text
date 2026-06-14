# Voz a texto

Proyecto Python para capturar audio desde el microfono, transcribirlo en
espanol con Faster Whisper, normalizar el texto resultante y escribirlo en la
aplicacion activa usando el teclado.

## Requisitos previos

- Python 3 instalado.
- Microfono funcional.
- Terminal con permisos suficientes para capturar teclado y microfono.

En algunos sistemas, la libreria `keyboard` puede requerir ejecutar la terminal
con permisos de administrador.

## Instalacion

Desde PowerShell, ubicarse en la carpeta del proyecto:

```powershell
cd C:\FOLDER\voz-a-texto
```

Crear y activar un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```powershell
pip install -r requirements.txt
```

## Ejecucion

Con el entorno virtual activo, ejecutar:

```powershell
python client.py
```

La primera ejecucion puede tardar porque Faster Whisper debe cargar o descargar
el modelo `medium`.

## Uso

- Presionar `ctrl+space` para iniciar la grabacion.
- Presionar `ctrl+space` otra vez para detener la grabacion y transcribir.
- Presionar `esc` para salir del script.

El script usa CPU con `compute_type="int8"`.

## Archivos principales

- `client.py`: captura audio, transcribe el contenido y escribe el texto final.
- `text_processing.py`: normaliza el texto transcrito.
- `requirements.txt`: lista las dependencias necesarias.
