# NexoraAssist API Documentation

**Base URL:** `http://localhost:8000`
**Interactive Docs (Swagger UI):** `http://localhost:8000/docs`

## 1. Root Endpoint
- **Method:** `GET`
- **Path:** `/`
- **Description:** Returns a welcome message and link to interactive Swagger documentation.
- **Success Response (`200 OK`):**
```json
{
  "message": "Welcome to NexoraAssist",
  "docs": "/docs"
}