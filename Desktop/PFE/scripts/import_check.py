import sys
try:
    import fastapi
    import uvicorn
    import sentence_transformers
    import pdfplumber
    from qdrant_client import QdrantClient
    print('IMPORT_CHECK: OK')
except Exception as e:
    print('IMPORT_CHECK: FAIL', repr(e))
    sys.exit(2)
