"""
Módulo de base de datos para el Sistema de Reconocimiento Facial con Detección de Emociones
Maneja todas las operaciones con SQLite para personas y emociones
"""

import sqlite3
import os
from datetime import datetime

class DatabaseManager:
    def __init__(self):
        """Inicializa la base de datos y crea las tablas si no existen"""
        self.db_path = os.path.join('database', 'emotions.db')
        self.init_database()
    
    def init_database(self):
        """Crea las tablas personas y emociones si no existen"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Tabla de personas
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS personas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    apellido TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL
                )
            ''')
            
            # Tabla de emociones
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS emociones (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    persona_id INTEGER NOT NULL,
                    emocion TEXT NOT NULL,
                    confianza REAL NOT NULL,
                    fecha TEXT NOT NULL,
                    hora TEXT NOT NULL,
                    FOREIGN KEY (persona_id) REFERENCES personas (id)
                )
            ''')
            
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Error al inicializar base de datos: {e}")
    
    def registrar_persona(self, nombre, apellido, email):
        """Registra una nueva persona en la base de datos"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO personas (nombre, apellido, email)
                VALUES (?, ?, ?)
            ''', (nombre, apellido, email))
            
            persona_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return persona_id
        except sqlite3.IntegrityError:
            return None  # Email ya existe
        except Exception as e:
            print(f"Error al registrar persona: {e}")
            return None
    
    def obtener_personas(self):
        """Obtiene todas las personas registradas"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT id, nombre, apellido, email FROM personas ORDER BY nombre')
            personas = cursor.fetchall()
            
            conn.close()
            return personas
        except Exception as e:
            print(f"Error al obtener personas: {e}")
            return []
    
    def guardar_emocion(self, persona_id, emocion, confianza):
        """Guarda una detección de emoción en la base de datos"""
        try:
            now = datetime.now()
            fecha = now.strftime('%Y-%m-%d')
            hora = now.strftime('%H:%M:%S')
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO emociones (persona_id, emocion, confianza, fecha, hora)
                VALUES (?, ?, ?, ?, ?)
            ''', (persona_id, emocion, confianza, fecha, hora))
            
            conn.commit()
            conn.close()
            
            return True
        except Exception as e:
            print(f"Error al guardar emoción: {e}")
            return False
    
    def obtener_historial_emociones(self, persona_id):
        """Obtiene el historial de emociones de una persona"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT emocion, confianza, fecha, hora
                FROM emociones
                WHERE persona_id = ?
                ORDER BY fecha DESC, hora DESC
            ''', (persona_id,))
            
            historial = cursor.fetchall()
            conn.close()
            
            # Convertir confianza a float si viene como bytes o string
            historial_limpio = []
            for registro in historial:
                emocion, confianza, fecha, hora = registro
                if isinstance(confianza, (bytes, str)):
                    try:
                        confianza = float(confianza)
                    except:
                        confianza = 0.0
                historial_limpio.append((emocion, confianza, fecha, hora))
            
            return historial_limpio
        except Exception as e:
            print(f"Error al obtener historial: {e}")
            return []
    
    def obtener_estadisticas_emociones(self, persona_id):
        """Obtiene estadísticas de emociones para generar reportes"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT emocion, COUNT(*) as count
                FROM emociones
                WHERE persona_id = ?
                GROUP BY emocion
                ORDER BY count DESC
            ''', (persona_id,))
            
            estadisticas = cursor.fetchall()
            conn.close()
            
            return estadisticas
        except Exception as e:
            print(f"Error al obtener estadísticas: {e}")
            return []
