# 📦 Herramienta de Automatización WhatsApp — `lote_joiner.py`

Automatiza el proceso de unión a grupos de WhatsApp por lotes, simulando clics en la interfaz web y de escritorio. Ideal para procesar cientos de enlaces sin intervención manual.

---

## 🚀 ¿Qué hace?

- Abre x cantidad de enlaces de grupos de whatsapp que escojas en el código por tandas desde un archivo CSV (este debe estar ubicado en la carpeta csv_manual)
- Simula los 3 clics necesarios para unirse al grupo:
  1. “Unirme al chat” en WhatsApp Web
  2. “Abrir WhatsApp” en el navegador
  3. “Unirse” dentro de WhatsApp Desktop
- Elimina cada enlace del CSV tras procesarlo
- Espera 60 segundos entre tandas para evitar saturación
- Repite automáticamente hasta que no queden enlaces pendientes

---

## 📁 Estructura esperada del CSV

Ubicado en `data/estado_enlaces.csv`, con al menos estas columnas:

```csv
Link,Status,Last Checked,Notes
https://chat.whatsapp.com/ABC123,PENDING,,
https://chat.whatsapp.com/DEF456,PENDING,,


Requisitos: tener Python 3.8 o superior, y las librerías `pyautogui` y `pandas` instaladas. Puedes hacerlo con:

También necesitas tener WhatsApp Desktop abierto y WhatsApp Web configurado para abrir enlaces directamente en el navegador.

Antes de ejecutar el script, debes calibrar las coordenadas de los tres clics. Para hacerlo, ejecuta este código:

```python
import pyautogui, time
print("Coloca el cursor sobre el botón...")
time.sleep(5)
print(pyautogui.position())

Coloca el cursor sobre cada botón (Unirme al chat, Abrir WhatsApp, Confirmar unión en WhatsApp Desktop) y anota las coordenadas. Luego actualiza estas variables en el script:

JOIN_BUTTON = (x1, y1)         # “Unirme al chat”
OPEN_WHATSAPP = (x2, y2)       # “Abrir WhatsApp”
CONFIRM_JOIN = (x3, y3)        # Botón dentro de WhatsApp Desktop

Ejemplo para pantalla 1600×900:

JOIN_BUTTON = (823, 597)
OPEN_WHATSAPP = (941, 234)
CONFIRM_JOIN = (782, 580)

Para ejecutar el script, usa:
 python -m utils.lote_joiner

 Sugerencias:
 1- Comienza poniendo los archivos csv en la carpeta "csv_manual"
 2- ejecuta "python main.py" en terminal para cargar los enlaces de whatsapp de los archivos de referencia
 3- calibra las coordenadas de los clics automaticos
 4- ejecuta  "python -m utils.lote_joiner" para ejecutar el programa