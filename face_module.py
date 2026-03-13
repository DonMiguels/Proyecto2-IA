"""
Módulo de reconocimiento facial y detección de emociones
Usa OpenCV para captura de video y DeepFace para análisis
"""

import cv2
import numpy as np
from deepface import DeepFace
import os
from datetime import datetime
import time

class FaceRecognitionModule:
    def __init__(self):
        """Inicializa el módulo de reconocimiento facial"""
        self.cap = None
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
    def iniciar_camara(self):
        """Inicia la captura de video desde la cámara"""
        try:
            # Liberar cámara anterior si existe
            if self.cap:
                self.cap.release()
                cv2.destroyAllWindows()
            
            # Esperar un momento antes de intentar abrir la cámara
            import time
            time.sleep(0.5)
            
            # Intentar diferentes índices de cámara
            for camera_index in range(3):  # Probar cámaras 0, 1, 2
                self.cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)  # Usar DirectShow en Windows
                
                if self.cap.isOpened():
                    # Configurar resolución
                    self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                    self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                    self.cap.set(cv2.CAP_PROP_FPS, 30)
                    
                    # Esperar a que la cámara esté lista
                    time.sleep(0.5)
                    
                    # Verificar que realmente podemos leer frames
                    ret, test_frame = self.cap.read()
                    if ret and test_frame is not None and test_frame.size > 0:
                        print(f"Cámara iniciada correctamente en índice {camera_index}")
                        return True
                    else:
                        self.cap.release()
            
            print("No se pudo acceder a ninguna cámara")
            return False
            
        except Exception as e:
            print(f"Error al iniciar cámara: {e}")
            if self.cap:
                self.cap.release()
                cv2.destroyAllWindows()
            return False
    
    def liberar_camara(self):
        """Libera los recursos de la cámara"""
        if self.cap:
            self.cap.release()
            cv2.destroyAllWindows()
    
    def detectar_rostro(self, frame):
        """Detecta rostros en un frame usando OpenCV"""
        try:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
            
            if len(faces) > 0:
                # Devolver el primer rostro detectado
                (x, y, w, h) = faces[0]
                return (x, y, w, h)
            return None
        except Exception as e:
            print(f"Error al detectar rostro: {e}")
            return None
    
    def analizar_emocion(self, frame):
        """Analiza la emoción en un frame usando DeepFace"""
        try:
            # Convertir frame a RGB (DeepFace usa RGB)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Analizar emoción con DeepFace
            analysis = DeepFace.analyze(
                rgb_frame,
                actions=['emotion'],
                enforce_detection=False
            )
            
            if isinstance(analysis, list):
                analysis = analysis[0]
            
            emocion = analysis['dominant_emotion']
            confianza = analysis['emotion'][emocion] / 100.0
            
            return emocion, confianza
            
        except Exception as e:
            print(f"Error al analizar emoción: {e}")
            return None, None
    
    def identificar_persona(self, frame, dataset_path='dataset'):
        """Identifica a una persona comparando con el dataset"""
        try:
            if not os.path.exists(dataset_path):
                return None
            
            # Buscar en el dataset usando DeepFace
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Obtener lista de personas registradas (solo carpetas que no sean de emociones)
            personas = []
            emociones_carpetas = {'angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise'}
            
            for item in os.listdir(dataset_path):
                item_path = os.path.join(dataset_path, item)
                if os.path.isdir(item_path) and item not in emociones_carpetas:
                    personas.append(item)
            
            if not personas:
                print("No se encontraron carpetas de personas en el dataset")
                return None
            
            # Intentar identificar con cada persona
            for persona in personas:
                persona_path = os.path.join(dataset_path, persona)
                for img_file in os.listdir(persona_path):
                    if img_file.lower().endswith(('.jpg', '.jpeg', '.png')):
                        img_path = os.path.join(persona_path, img_file)
                        
                        try:
                            # Comparar frame con imagen de referencia
                            result = DeepFace.verify(
                                rgb_frame,
                                img_path,
                                enforce_detection=False,
                                detector_backend='opencv'
                            )
                            
                            if result['verified']:
                                print(f"Persona identificada: {persona}")
                                return persona
                        except Exception as e:
                            continue
            
            return None
            
        except Exception as e:
            print(f"Error al identificar persona: {e}")
            return None
    
    def capturar_rostros(self, persona_nombre, num_capturas=5, intervalo=2):
        """Captura múltiples imágenes del rostro de una persona"""
        if not self.iniciar_camara():
            print("Error: No se pudo iniciar la cámara")
            return False
        
        try:
            # Crear directorio para la persona
            persona_path = os.path.join('dataset', persona_nombre)
            os.makedirs(persona_path, exist_ok=True)
            
            capturas_realizadas = 0
            ultima_captura = 0
            
            print(f"Capturando {num_capturas} imágenes de {persona_nombre}...")
            print("Mire hacia la cámara y mantenga una posición neutra")
            print("Presione 'q' para cancelar")
            
            # Dar tiempo para que la cámara se estabilice
            import time
            time.sleep(1)
            
            while capturas_realizadas < num_capturas:
                ret, frame = self.cap.read()
                if not ret:
                    print("Error: No se puede leer el frame de la cámara")
                    continue
                
                if frame is None:
                    print("Error: Frame nulo recibido")
                    continue
                
                # Detectar rostro
                face_rect = self.detectar_rostro(frame)
                
                if face_rect:
                    x, y, w, h = face_rect
                    # Dibujar rectángulo alrededor del rostro
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                    
                    # Mostrar contador
                    cv2.putText(frame, f"Captura {capturas_realizadas + 1}/{num_capturas}", 
                               (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                    
                    # Capturar automáticamente cada intervalo segundos
                    current_time = time.time()
                    if current_time - ultima_captura >= intervalo:
                        # Guardar imagen
                        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                        filename = f"{persona_nombre}_{timestamp}.jpg"
                        filepath = os.path.join(persona_path, filename)
                        
                        # Recortar solo el rostro
                        face_img = frame[y:y+h, x:x+w]
                        if face_img.size > 0:  # Verificar que la imagen no esté vacía
                            cv2.imwrite(filepath, face_img)
                            capturas_realizadas += 1
                            ultima_captura = current_time
                            print(f"Captura {capturas_realizadas}/{num_capturas} guardada")
                        else:
                            print("Error: Imagen de rostro vacía")
                else:
                    cv2.putText(frame, "No se detecta rostro - Acerque su cara", 
                               (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                
                cv2.imshow('Captura de Rostro', frame)
                
                # Salir con 'q'
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    print("Captura cancelada por el usuario")
                    break
            
            self.liberar_camara()
            print(f"Captura finalizada. Se guardaron {capturas_realizadas}/{num_capturas} imágenes")
            return capturas_realizadas >= num_capturas
            
        except Exception as e:
            print(f"Error durante la captura: {e}")
            self.liberar_camara()
            return False
    
    def deteccion_emociones_tiempo_real(self, callback_emocion=None):
        """Realiza detección de emociones en tiempo real"""
        print("Iniciando detección de emociones...")
        
        if not self.iniciar_camara():
            print("Error: No se pudo iniciar la cámara para detección de emociones")
            return False
        
        try:
            ultima_emocion = None
            ultima_emocion_time = 0
            frame_count = 0
            
            print("Detección de emociones iniciada")
            print("Presione 'q' en la ventana de la cámara para detener")
            
            # Dar tiempo para que la cámara se estabilice
            import time
            time.sleep(1)
            
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    print("Error: No se puede leer el frame de la cámara")
                    time.sleep(0.1)  # Pequeña pausa antes de reintentar
                    continue
                
                if frame is None:
                    print("Error: Frame nulo recibido")
                    continue
                
                frame_count += 1
                
                # Procesar cada 2 frames para mayor fluidez
                if frame_count % 2 != 0:
                    continue
                
                # Detectar rostro
                face_rect = self.detectar_rostro(frame)
                
                if face_rect:
                    x, y, w, h = face_rect
                    
                    # Dibujar rectángulo con estilo moderno
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 3)
                    cv2.rectangle(frame, (x, y), (x+w, y+30), (0, 255, 0), -1)  # Barra superior
                    
                    try:
                        # Analizar emoción
                        emocion, confianza = self.analizar_emocion(frame)
                        
                        # Identificar persona
                        persona = self.identificar_persona(frame)
                        
                        # Mostrar información con estilo moderno
                        if persona:
                            # Nombre de persona
                            cv2.putText(frame, persona, 
                                       (x + 10, y + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                        else:
                            cv2.putText(frame, "No identificado", 
                                       (x + 10, y + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                        
                        if emocion:
                            # Emoción con emoji y color
                            emoji_map = {
                                'happy': '😊', 'sad': '😢', 'angry': '😠', 
                                'surprise': '😲', 'fear': '😨', 'disgust': '🤢', 'neutral': '😐'
                            }
                            emoji = emoji_map.get(emocion, '🙂')
                            
                            # Fondo para emoción
                            cv2.rectangle(frame, (10, 50), (250, 140), (0, 0, 0), -1)
                            cv2.rectangle(frame, (10, 50), (250, 140), (0, 255, 0), 2)
                            
                            cv2.putText(frame, f"{emoji} {emocion.upper()}", 
                                       (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
                            cv2.putText(frame, f"Confianza: {confianza:.1%}", 
                                       (20, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                            
                            # Hora actual
                            hora_actual = datetime.now().strftime('%H:%M:%S')
                            cv2.putText(frame, f"🕐 {hora_actual}", 
                                       (20, 135), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (100, 255, 100), 2)
                        else:
                            cv2.putText(frame, "Analizando...", 
                                       (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
                            
                            # Llamar callback si la emoción cambió o es la primera detección
                            current_time = time.time()
                            if (emocion != ultima_emocion or 
                                current_time - ultima_emocion_time > 5):  # Guardar cada 5 segundos mínimo
                                
                                if callback_emocion and persona:
                                    callback_emocion(persona, emocion, confianza)
                                    print(f"Emoción guardada: {persona} - {emocion} ({confianza:.1%})")
                                
                                ultima_emocion = emocion
                                ultima_emocion_time = current_time
                    
                    except Exception as e:
                        print(f"Error al analizar emoción: {e}")
                        cv2.putText(frame, "Error en análisis", 
                                   (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                else:
                    # Mensaje cuando no se detecta rostro
                    cv2.rectangle(frame, (10, 10), (400, 60), (0, 0, 0), -1)
                    cv2.rectangle(frame, (10, 10), (400, 60), (0, 0, 255), 2)
                    cv2.putText(frame, "👤 No se detecta rostro - Acerque su cara a la cámara", 
                               (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                
                # Agregar título y footer
                cv2.rectangle(frame, (0, 0), (frame.shape[1], 40), (0, 0, 0), -1)
                cv2.putText(frame, "🎭 DETECCIÓN DE EMOCIONES EN TIEMPO REAL", 
                           (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                
                cv2.rectangle(frame, (0, frame.shape[0]-30), (frame.shape[1], frame.shape[0]), (0, 0, 0), -1)
                cv2.putText(frame, "Presione 'q' o ESC para salir | 🤖 IA Facial Recognition System", 
                           (10, frame.shape[0]-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                
                # Mostrar frame
                cv2.imshow('Deteccion de Emociones', frame)
                
                # Salir con 'q' o ESC
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q') or key == 27:  # 27 es ESC
                    print("Detección de emociones detenida por el usuario")
                    break
            
            self.liberar_camara()
            return True
            
        except Exception as e:
            print(f"Error en detección de emociones: {e}")
            self.liberar_camara()
            return False
