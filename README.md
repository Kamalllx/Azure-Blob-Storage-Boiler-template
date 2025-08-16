### Quick Start Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Test the API
curl -X POST "http://localhost:8000/upload/" -F "file=@test.txt"

```

### Usage Examples

### Upload a File

```bash
curl -X POST "http://localhost:8000/upload/" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@my_document.pdf"

```

### List Files

```bash
curl -X GET "http://localhost:8000/files/"

```

### Download a File

```bash
curl -X GET "http://localhost:8000/download/my_document.pdf" \
  --output downloaded_file.pdf

```

### Delete a File

```bash
curl -X DELETE "http://localhost:8000/delete/my_document.pdf"

```

---

## Basics of Azure Blob Storage :

- https://typical-bangle-ad8.notion.site/Azure-Blob-Storage-CMTI-Report-25190ba61d48805ba289d4b761e5910c
