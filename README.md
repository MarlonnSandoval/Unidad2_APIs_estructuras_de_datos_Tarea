# Unidad2_APIs_estructuras_de_datos_Tarea

# Sistema de Gestión de Pedidos para una Tienda en Línea

## Introducción

Para esta actividad se desarrolló una API con **FastAPI** para gestionar los productos
y pedidos de una tienda en línea, sin usar una base de datos externa. Todo se guarda en
memoria usando dos estructuras de datos implementadas desde cero en Python: un **Árbol
Binario de Búsqueda (BST)** para el catálogo de productos y una **Lista Enlazada** para
los pedidos. También se usó el módulo `json` para serializar y deserializar la
información que entra y sale de la API.


---

## ¿Cómo está organizado el proyecto?

El proyecto se divide en tres partes:

- **Productos:** se guardan en un BST, ordenados por su ID. Así buscar un producto no
  requiere revisar todos uno por uno, sino que en promedio se descarta la mitad de las
  opciones en cada paso.
- **Pedidos:** se guardan en una lista enlazada, donde cada pedido apunta al siguiente.
  Esto hace sencillo agregar y eliminar pedidos sin reorganizar toda la estructura.
- **API:** expone los endpoints, valida los datos de entrada con Pydantic y se encarga
  de conectar los productos con los pedidos.

---

## API

- **Productos:** registrar un producto y consultarlo por su ID.
- **Pedidos:** crear, consultar, listar, actualizar y eliminar pedidos.


## Pruebas de funcionamiento (Postman)

Se probó cada endpoint con Postman, revisando tanto los casos exitosos como los errores
(IDs duplicados y recursos inexistentes).

  ![Prueba1](assets/Captura_1.png)
  ![Prueba2](assets/Captura_2.png)
  ![Prueba3](assets/Captura_3.png)
  ![Prueba4](assets/Captura_4.png)
  ![Prueba5](assets/Captura_5.png)
---

## Cómo ejecutarlo

1. Instalar las dependencias: `pip install -r requirements.txt`
2. Iniciar el servidor: `uvicorn app:app --reload`
3. Abrir `http://127.0.0.1:8000/docs` para probar los endpoints desde la documentación
   interactiva.

---

## Conclusiones y observaciones

- Trabajar con un BST y una lista enlazada ayudó a entender en la práctica por qué cada
  estructura conviene en distintos casos: el árbol para buscar rápido y la lista para
  insertar y eliminar con facilidad.
- Usar `json.dumps()` y `json.loads()` de forma explícita permitió ver cómo se
  transforman los datos entre diccionarios de Python y texto JSON.
- Esta vez se incluyeron `requirements.txt` y `.gitignore` (para no subir `__pycache__`
  ni entornos virtuales), se devuelve `404` cuando un recurso no existe y se agregaron
  capturas de Postman como evidencia.
- **Puntos a mejorar:** los datos se pierden al detener el servidor porque viven en
  memoria, así que a futuro se podrían guardar en archivos `.json`. También sería bueno
  dividir los endpoints en `routers/` con `APIRouter` y `include_router()` para dejar el
  archivo principal más limpio, y agregar pruebas automáticas con `pytest`.

---

## Declaración de uso de Inteligencia Artificial

Para esta actividad utilicé asistentes de inteligencia artificial (`[indica aquí cuáles
usaste, por ejemplo Gemini y Claude]`) como herramienta de apoyo. Me sirvieron para
entender mejor cómo funcionan el BST y la lista enlazada, aclarar el proceso de
serialización con `json`, revisar y ajustar el código. Todo el código fue revisado, adaptado y probado por mí de forma local con
Postman.
