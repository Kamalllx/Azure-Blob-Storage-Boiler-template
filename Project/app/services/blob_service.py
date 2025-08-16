from azure.storage.blob import BlobServiceClient, BlobSasPermissions, generate_blob_sas
from typing import List, Optional
from datetime import datetime, timedelta
import io

class BlobStorageService:
    def __init__(self, connection_string: str, container_name: str):
        self.blob_service = BlobServiceClient.from_connection_string(connection_string)
        self.container_name = container_name
        self._ensure_container_exists()
    
    def _ensure_container_exists(self):
        """Create container if it doesn't exist"""
        try:
            container_client = self.blob_service.get_container_client(self.container_name)
            container_client.create_container()
        except Exception:
            pass  # Container already exists
    
    async def upload_blob(self, blob_name: str, data: bytes, metadata: dict = None) -> str:
        """Upload blob to storage"""
        blob_client = self.blob_service.get_blob_client(
            container=self.container_name,
            blob=blob_name
        )
        
        blob_client.upload_blob(data, overwrite=True, metadata=metadata)
        return blob_name
    
    def download_blob(self, blob_name: str) -> bytes:
        """Download blob from storage"""
        blob_client = self.blob_service.get_blob_client(
            container=self.container_name,
            blob=blob_name
        )
        
        return blob_client.download_blob().readall()
    
    def list_blobs(self, prefix: str = None) -> List[dict]:
        """List all blobs in container"""
        container_client = self.blob_service.get_container_client(self.container_name)
        blob_list = container_client.list_blobs(name_starts_with=prefix)
        
        blobs = []
        for blob in blob_list:
            blobs.append({
                "name": blob.name,
                "size": blob.size,
                "last_modified": blob.last_modified,
                "metadata": blob.metadata
            })
        
        return blobs
    
    def delete_blob(self, blob_name: str) -> bool:
        """Delete blob from storage"""
        try:
            blob_client = self.blob_service.get_blob_client(
                container=self.container_name,
                blob=blob_name
            )
            blob_client.delete_blob()
            return True
        except Exception:
            return False
    
    def generate_sas_url(self, blob_name: str, hours: int = 1) -> str:
        """Generate temporary access URL"""
        # You'll need to implement this based on your account details
        pass