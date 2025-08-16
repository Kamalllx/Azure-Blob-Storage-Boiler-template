from fastapi import FastAPI, File, UploadFile, HTTPException, Depends
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .services.blob_service import BlobStorageService
import io
from typing import List

app = FastAPI(title=settings.app_name, debug=settings.debug)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize blob service
blob_service = BlobStorageService(
    connection_string=settings.azure_storage_connection_string,
    container_name=settings.azure_storage_container
)

@app.get("/")
async def root():
    return {"message": "Azure Blob Storage API is running!"}

@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    """Upload a file to Azure Blob Storage"""
    try:
        content = await file.read()
        
        blob_name = await blob_service.upload_blob(
            blob_name=file.filename,
            data=content,
            metadata={
                "original_name": file.filename,
                "upload_date": datetime.utcnow().isoformat(),
                "content_type": file.content_type
            }
        )
        
        return {
            "message": "File uploaded successfully",
            "blob_name": blob_name,
            "size": len(content)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download/{filename}")
async def download_file(filename: str):
    """Download a file from Azure Blob Storage"""
    try:
        content = blob_service.download_blob(filename)
        
        return StreamingResponse(
            io.BytesIO(content),
            media_type='application/octet-stream',
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
    except Exception as e:
        raise HTTPException(status_code=404, detail="File not found")

@app.get("/files/")
async def list_files():
    """List all files in the storage"""
    try:
        files = blob_service.list_blobs()
        return {"files": files}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/delete/{filename}")
async def delete_file(filename: str):
    """Delete a file from storage"""
    try:
        success = blob_service.delete_blob(filename)
        if success:
            return {"message": f"File {filename} deleted successfully"}
        else:
            raise HTTPException(status_code=404, detail="File not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)