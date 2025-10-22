# Actividad de Criptografía

Aplicación de escritorio con interfaz gráfica (Tkinter) para demostrar diferentes métodos de encriptación y desencriptación.

## Instalación

1. Asegurar de tener Python 3.8+ instalado
2. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
python crypto_app.py
```

## Métodos Incluidos

### 1. **Cifrado César**
- Cifrado de sustitución clásico
- Desplaza cada letra del alfabeto
- Reversible con el mismo desplazamiento

### 2. **Base64**
- Codificación (no encriptación real)
- Convierte binario a texto ASCII
- Reversible, sin seguridad

### 3. **MD5 Hash**
- Función hash de 128 bits
- **Unidireccional** - no se puede desencriptar
- Obsoleto para uso de seguridad

### 4. **SHA-256 Hash**
- Función hash de 256 bits
- **Unidireccional** - no se puede desencriptar
- Más seguro que MD5

### 5. **bcrypt Hash**
- Hash diseñado para contraseñas
- Incluye salt automático
- **Unidireccional** - no se puede desencriptar

### 6. **Fernet (Simétrico)**
- Basado en AES-128-CBC
- Usa la misma clave para encriptar/desencriptar
- Moderno y seguro

### 7. **AES (Simétrico)**
- Advanced Encryption Standard
- Estándar mundial de encriptación
- Muy seguro

### 8. **DES (Simétrico)**
- Data Encryption Standard
- Antiguo y obsoleto
- Solo para fines educativos

### 9. **RSA (Asimétrico)**
- Usa par de claves (pública/privada)
- Clave pública encripta
- Clave privada desencripta

## Uso

1. Selecciona un método de criptografía
2. Ingresa el texto a encriptar
3. Haz clic en "Encriptar" para ver el resultado
4. Para métodos reversibles, copia el resultado al campo de entrada
5. Haz clic en "Desencriptar" para recuperar el texto original

## Notas Importantes

- Los métodos hash (MD5, SHA-256, bcrypt) son **unidireccionales**
- Las claves se generan automáticamente y se mantienen en memoria durante la sesión
- Al cerrar la aplicación, todas las claves se pierden
- Esta es una herramienta educativa, no usar para datos sensibles en producción
