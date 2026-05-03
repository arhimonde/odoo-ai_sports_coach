# Entrenador de Biomecánica Deportiva con IA 🏋️‍♂️🤖

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-blue?style=for-the-badge)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-Multimedia-yellow?style=for-the-badge)

Un entrenador deportivo en tiempo real impulsado por IA que utiliza visión artificial para analizar la biomecánica humana y proporcionar retroalimentación inmediata para la corrección de la postura.

## 🌟 Características Principales

- **Estimación de Pose en Tiempo Real**: Utiliza YOLOv8-Pose para rastrear 17 puntos clave humanos con altos FPS.
- **Motor Matemático Biométrico**: Módulo de trigonometría personalizado para calcular ángulos articulares precisos (ej. flexión de rodilla).
- **HUD de Retroalimentación Visual**: Superposición en tiempo real que muestra los ángulos articulares con indicadores de seguridad por colores (Verde = Seguro, Rojo = Advertencia).
- **Corrección por Audio**: Generación dinámica de sonido usando `pygame` para alertar al usuario cuando su postura alcanza un umbral peligroso.
- **Sin Archivos Externos**: Todos los sonidos de alerta se sintetizan en memoria usando `numpy`, haciendo que el proyecto sea totalmente portátil.

## 🚀 Inicio Rápido

### 1. Clonar el repositorio
```bash
git clone https://github.com/arhimonde/odoo-ai_sports_coach.git
cd odoo-ai_sports_coach
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Ejecutar el Entrenador
```bash
python ai_coach.py
```

## 📐 Cómo funciona

El sistema monitorea tres puntos clave específicos en la pierna derecha:
1. **Cadera Derecha** (Índice 12)
2. **Rodilla Derecha** (Índice 14)
3. **Tobillo Derecho** (Index 16)

Usando el módulo `math_utils.py`, calcula el ángulo interior de la rodilla. Si el ángulo cae por debajo de los **70 grados** (indicando una sentadilla profunda que podría ser insegura para principiantes), el sistema:
- Cambia el texto de la pantalla a **ROJO**.
- Activa un sonido de **BEEP** a través del mezclador de audio.

## 🛠️ Estructura del Proyecto

- `ai_coach.py`: Bucle principal de la aplicación y procesamiento de video.
- `math_utils.py`: Funciones de cálculo geométrico.
- `requirements.txt`: Lista de dependencias de Python.

---
Desarrollado para el monitoreo del rendimiento deportivo en tiempo real y la prevención de lesiones.
