# Generador de Códigos QR con FastAPI

Este proyecto es un servicio web sencillo que utiliza **FastAPI** para generar dinámicamente Códigos QR a partir de cualquier texto o URL, devolviendo la imagen directamente a través de una solicitud HTTP.

## Características

* **Generación Rápida:** Crea imágenes PNG de Códigos QR al instante.
* **API Web:** Accesible mediante un *endpoint* HTTP.
* **Basado en Python:** Utiliza librerías estándar como `qrcode` y `Pillow`.

## Para iniciar el servidor usar este comando

python -m uvicorn qr_api:app --reload

## URL del qr, modificar despues del data= para el mensaje o url que desees que se muestre

http://127.0.0.1:8000/qr?data=Hola+mundo+desde+FastAPI