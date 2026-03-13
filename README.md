# Sistema de Reconocimiento Facial con Detección de Emociones

Una aplicación de escritorio simple y funcional que permite registrar personas, capturar rostros, detectar emociones en tiempo real y generar reportes detallados.

## Tecnologías Utilizadas

- **Python 3** - Lenguaje principal
- **OpenCV** - Captura y procesamiento de video
- **DeepFace** - Reconocimiento facial y detección de emociones con modelos preentrenados
- **SQLite** - Base de datos ligera para almacenamiento
- **Tkinter + ttk** - Interfaz gráfica minimalista
- **Matplotlib** - Generación de gráficos para reportes
- **NumPy** - Operaciones numéricas
- **Pandas** - Manejo de datos

## Características Principales

1. **Registro de Personas**: Formulario simple para registrar personas con nombre, apellido y email
2. **Captura de Rostros**: Captura automática de múltiples imágenes faciales para el reconocimiento
3. **Detección de Emociones**: Análisis en tiempo real de emociones faciales (feliz, triste, enojado, sorprendido, neutral, etc.)
4. **Identificación Automática**: Reconocimiento de personas registradas usando el dataset de rostros
5. **Registro Automático**: Guardado automático de cada emoción detectada con timestamp
6. **Reportes Detallados**: Historial completo y gráficos de distribución de emociones

## Instalación

### Requisitos Previos

- Python 3.8 o superior
- Cámara web funcional
- Sistema operativo: Windows, Linux o macOS

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   # Si tienes el proyecto en un repositorio
   git clone <url-del-repositorio>
   cd Proyecto2-IA
   ```

2. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verificar instalación**
   ```bash
   # Verificar que OpenCV funciona correctamente
   python -c "import cv2; print('OpenCV version:', cv2.__version__)"
   
   # Verificar que DeepFace funciona
   python -c "from deepface import DeepFace; print('DeepFace instalado correctamente')"
   ```

## Uso

### Ejecutar la Aplicación

```bash
python app.py
```

### Flujo de Uso

1. **Registro Inicial**
   - Al iniciar, aparece la ventana de registro
   - Complete los campos: Nombre, Apellido, Email
   - Click en "Registrar Persona"
   - Puede registrar varias personas si lo desea

2. **Menú Principal**
   - Click en "Ir al Menú Principal" después de registrar personas
   - Tendrá acceso a tres opciones principales:
     - **Capturar Rostro**: Para tomar fotos faciales
     - **Detectar Emociones**: Para análisis en tiempo real
     - **Generar Reporte**: Para ver historial y estadísticas

3. **Captura de Rostros**
   - Seleccione una persona de la lista
   - La cámara se abrirá automáticamente
   - Mantenga una posición neutra frente a la cámara
   - El sistema capturará 5 imágenes automáticamente cada 2 segundos
   - Las imágenes se guardan en la carpeta `dataset/`

4. **Detección de Emociones**
   - Click en "Detectar Emociones"
   - La cámara se abrirá mostrando:
     - Nombre de la persona identificada
     - Emoción detectada
     - Nivel de confianza
     - Hora actual
   - Las emociones se guardan automáticamente en la base de datos
   - Presione 'q' en la ventana de la cámara para detener

5. **Generar Reportes**
   - Seleccione una persona de la lista
   - Verá dos pestañas:
     - **Historial**: Lista completa de detecciones con fecha y hora
     - **Gráfico**: Visualización de la distribución de emociones

## Estructura del Proyecto

```
Proyecto2-IA/
├── app.py              # Aplicación principal con interfaz Tkinter
├── database.py         # Módulo de base de datos SQLite
├── face_module.py      # Módulo de reconocimiento facial y detección de emociones
├── requirements.txt    # Dependencias del proyecto
├── README.md          # Documentación del proyecto
├── dataset/           # Carpeta para imágenes faciales (se crea automáticamente)
└── database/          # Carpeta para base de datos SQLite (se crea automáticamente)
    └── emotions.db    # Base de datos con personas y emociones
```

## Base de Datos

### Tabla `personas`
- `id`: Identificador único
- `nombre`: Nombre de la persona
- `apellido`: Apellido de la persona
- `email`: Email único

### Tabla `emociones`
- `id`: Identificador único
- `persona_id`: Referencia a la persona
- `emocion`: Emoción detectada
- `confianza`: Nivel de confianza (0.0 - 1.0)
- `fecha`: Fecha de detección
- `hora`: Hora de detección

## Emociones Detectadas

El sistema puede detectar las siguientes emociones usando DeepFace:
- Happy (Feliz)
- Sad (Triste)
- Angry (Enojado)
- Surprise (Sorprendido)
- Fear (Miedo)
- Disgust (Disgusto)
- Neutral (Neutral)

## Solución de Problemas

### Problemas Comunes

1. **La cámara no se abre**
   - Verifique que la cámara esté conectada y funcionando
   - Cierre otras aplicaciones que puedan estar usando la cámara
   - Reinicie la aplicación

2. **No se detectan rostros**
   - Asegúrese de tener buena iluminación
   - Mire directamente hacia la cámara
   - Evite obstrucciones en el rostro (gafas, mascarillas)

3. **Error al instalar dependencias**
   - Actualice pip: `pip install --upgrade pip`
   - Instale manualmente: `pip install opencv-python deepface numpy pandas matplotlib pillow`

4. **Error de DeepFace**
   - La primera vez que ejecuta DeepFace, descargará modelos preentrenados
   - Asegúrese de tener conexión a internet la primera vez
   - Espere a que se descarguen los modelos (puede tardar varios minutos)

### Requisitos del Sistema

- **Memoria RAM**: Mínimo 4GB (recomendado 8GB)
- **Procesador**: Intel i3 o superior
- **Cámara**: WebCam con resolución mínima 640x480
- **Espacio en disco**: 2GB libres para modelos y datos

## Notas Técnicas

- La aplicación utiliza modelos preentrenados de DeepFace, no requiere entrenamiento
- Los modelos se descargan automáticamente la primera vez que se ejecuta
- La base de datos SQLite es ligera y no requiere configuración adicional
- La interfaz está diseñada para ser minimalista y fácil de usar

## Licencia

Este proyecto es para fines educativos y de demostración.

## Contacto

Para consultas o problemas técnicos, revise la sección de solución de problemas o consulte la documentación oficial de las librerías utilizadas.
