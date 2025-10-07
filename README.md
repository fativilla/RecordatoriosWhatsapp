# 💃 Recordatorio de Pagos - Academia de Danza | Payment Reminder App - Dance Academy 🩰

---

## 🇪🇸 Versión en Español

### 🩰 Descripción

Un programa en **Python con interfaz gráfica (Tkinter)** que permite **enviar recordatorios automáticos por WhatsApp** a los alumnos de una academia de danza cuyos pagos están próximos a vencer.

---

### 🚀 Funcionalidades principales

✅ **Carga de planilla Excel (.xlsx)** con los datos de los alumnos  
✅ **Visualización en tabla** dentro de la interfaz  
✅ **Envío automático de recordatorios** por WhatsApp con `pywhatkit`  
✅ **Validación automática del número de teléfono** (agrega el código +595 para Paraguay)  
✅ **Filtro inteligente:** solo envía mensajes a los alumnos con estado “Pendiente” y con fecha de vencimiento dentro de los próximos **3 días**

---

### 🧠 Requisitos previos

Antes de ejecutar el programa, asegurate de tener instalado **Python 3.8 o superior**.  
Luego, creá un entorno virtual e instalá las dependencias.

```bash
python -m venv venv
venv\Scripts\activate      # En Windows
source venv/bin/activate   # En Mac o Linux

pip install pandas pywhatkit openpyxl tk
```

---

### 🧾 Formato del archivo Excel

El programa necesita un archivo Excel con las siguientes columnas:

| Nombre | Teléfono | Fecha de vencimiento | Estado |
|:-------|:----------|:----------------------|:--------|
| Ana López | 0981123456 | 2025-10-05 | Pendiente |
| María Díaz | 0982765432 | 2025-10-10 | Pagado |

📌 **Notas:**
- Los números pueden estar con o sin el “+595”.
- El estado debe ser “Pendiente” o “Pagado”.
- Las fechas deben estar en formato válido de Excel.

---

### 💡 Cómo usarlo

1. Ejecutá el script:
   ```bash
   python recordatorio_pagos.py
   ```
2. En la ventana que aparece:
   - Hacé clic en **📂 Cargar Excel** y seleccioná el archivo `.xlsx`.
   - Verificá que los datos aparezcan correctamente en la tabla.
   - Presioná **📤 Enviar recordatorios** para enviar los mensajes automáticos.

> 💬 Se abrirá WhatsApp Web y se enviarán los mensajes uno por uno.  
> El programa espera unos segundos entre cada envío para evitar bloqueos.

---

### 🧱 Estructura del proyecto

```
recordatorio_pagos/
│
├── recordatorio_pagos.py   # Código principal de la app
├── requirements.txt        # Dependencias (opcional)
└── README.md               # Este archivo
```

---

### ⚙️ Dependencias utilizadas

- **tkinter** → Interfaz gráfica  
- **pandas** → Lectura de archivos Excel  
- **pywhatkit** → Envío de mensajes por WhatsApp  
- **datetime / time** → Manejo de fechas y temporizadores  

---

### ⚠️ Recomendaciones

- Tené **WhatsApp Web iniciado** antes de enviar los mensajes.  
- No cierres el navegador mientras se envían.  
- Para evitar bloqueos de WhatsApp, no envíes más de 20 mensajes seguidos sin pausas.  

---

### 💛 Créditos

Desarrollado por fativilla  
Inspirado en la necesidad real de academias de danza de **automatizar recordatorios de pago** sin usar sistemas costosos.

---

## 🇬🇧 English Version

### 🩰 Description

A **Python desktop application (Tkinter)** that automatically **sends WhatsApp payment reminders** to dance academy students whose payments are about to expire.

---

### 🚀 Main Features

✅ **Load Excel file (.xlsx)** with student data  
✅ **Table view** inside the interface  
✅ **Automatic WhatsApp reminders** using `pywhatkit`  
✅ **Automatic phone number validation** (adds +595 country code for Paraguay)  
✅ **Smart filter:** only sends messages to students marked as “Pending” with due dates within the next **3 days**

---

### 🧠 Requirements

Make sure you have **Python 3.8 or later** installed.  
Then create a virtual environment and install the required dependencies:

```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac or Linux

pip install pandas pywhatkit openpyxl tk
```

---

### 🧾 Excel File Format

Your Excel file should include the following columns:

| Name | Phone | Due Date | Status |
|:-----|:--------|:----------|:--------|
| Ana López | 0981123456 | 2025-10-05 | Pending |
| María Díaz | 0982765432 | 2025-10-10 | Paid |

📌 **Notes:**
- Numbers can include or omit the “+595”.
- The “Status” column should contain “Pending” or “Paid”.
- Dates must be valid Excel date formats.

---

### 💡 How to Use

1. Run the script:
   ```bash
   python recordatorio_pagos.py
   ```
2. In the application window:
   - Click **📂 Load Excel** and select your `.xlsx` file.
   - Verify the data is displayed correctly in the table.
   - Press **📤 Send Reminders** to start sending messages automatically.

> 💬 WhatsApp Web will open and messages will be sent one by one.  
> The program waits a few seconds between each message to avoid being blocked.

---

### 🧱 Project Structure

```
recordatorio_pagos/
│
├── recordatorio_pagos.py   # Main app code
├── requirements.txt        # Dependencies (optional)
└── README.md               # This file
```

---

### ⚙️ Dependencies Used

- **tkinter** → GUI interface  
- **pandas** → Excel data handling  
- **pywhatkit** → WhatsApp message automation  
- **datetime / time** → Date and time management  

---

### ⚠️ Recommendations

- Make sure **WhatsApp Web is logged in** before sending messages.  
- Do not close the browser while messages are being sent.  
- Avoid sending more than 20 messages in a row to prevent being blocked.  

---

### 💛 Credits

Developed by fativilla   
Inspired by the real-world need of dance academies to **automate payment reminders** without expensive systems.
