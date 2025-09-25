from fastapi import APIRouter, File, UploadFile, HTTPException
import fitz

MAX_FILE_SIZE = 3 * 1024 * 1024

router = APIRouter(
    prefix="/upload-cv",
    tags=["CV"],
)


@router.post("/")
async def upload_cv(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        return {"error": "Only PDF format."}

    contents = await file.read()

    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Max file size 3 MB",
        )

    try:
        doc = fitz.open(stream=contents, filetype="pdf")
    except Exception as e:
        raise HTTPException(
            status_code=400, detail=f"No se pudo leer el PDF: {e}"
        )

    full_text = ""
    for page in doc:
        full_text += page.get_text("text") + "\n"  # "text" extrae solo texto

    return {
        "filename": file.filename,
        "size": len(contents),
        "text": full_text,
    }
