from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
import qrcode
from io import BytesIO

# Inicializa la aplicación FastAPI
app = FastAPI(
    title="QR Code Generator API",
    description="Servicio para generar códigos QR a partir de texto o URL."
)

def generar_qr_como_bytes(data: str) -> BytesIO:
    """
    Genera un código QR para los datos proporcionados y lo devuelve como 
    un objeto BytesIO (datos binarios en memoria).
    """
    if not data:
        raise ValueError("Los datos a codificar no pueden estar vacíos.")
        
    # 1. Configuración y Generación del QR
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    # 2. Creación de la imagen 
    img = qr.make_image(fill_color="black", back_color="white")

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0) 
    
    return buffer

@app.get(
    "/qr",
    summary="Generar Código QR",
    response_description="Imagen PNG del Código QR",
    responses={
        200: {
            "content": {"image/png": {}},
            "description": "Devuelve la imagen PNG del código QR.",
        }
    }
)
async def get_qr_code(
    data: str
):
    """
    Endpoint que toma una cadena de texto (`data`) y devuelve 
    directamente el código QR correspondiente como una imagen PNG.
    """
    try:
        qr_bytes = generar_qr_como_bytes(data)
        return Response(content=qr_bytes.read(), media_type="image/png")

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        print(f"Error interno: {e}")
        raise HTTPException(status_code=500, detail="Error interno al generar el QR.")

