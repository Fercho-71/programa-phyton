Aquí tienes una propuesta para el archivo `README.md`. Está diseñado con una estructura clara, limpia y profesional, ideal para una entrega académica de la UNAD, destacando los componentes técnicos requeridos en la evaluación.

---

# Sistema de Auditoría de Inventario

Este proyecto contiene la solución programática en Python para el **Problema 3 - Auditoría de Inventario**, desarrollado como parte de la **Fase 5: Evaluación Final POA** para el curso de Fundamentos de Programación.

El sistema evalúa de manera automática las existencias actuales de una lista de artículos frente a sus topes mínimos permitidos, determinando con precisión qué productos requieren reabastecimiento y en qué cantidad exacta.

---

## 👥 Datos del Estudiante

* **Nombre:** Oscar Fernando Hincapié Hernández
* **Programa:** Ingeniería de Sistemas
* **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
* **Curso:** Fundamentos de Programación (Código: 213022)

---

## 🛠️ Características del Programa

* **Estructura de Datos Matriz:** Almacenamiento organizado de la información de los productos utilizando listas de listas (`[Código, Nombre, Stock Actual, Stock Mínimo]`).
* **Modularidad:** Separación limpia entre la lógica de negocio (cálculo de pedidos), el procesamiento de datos (generación de informes) y el punto de entrada del programa.
* **Manejo de Excepciones:** Estructura `try-except` implementada en el bloque principal para asegurar la robustez del script ante fallos imprevistos.
* **Salida Formateada:** Interfaz de consola limpia, tabulada y de fácil lectura para el auditor.

---

## 📊 Lógica de Negocio

El núcleo del programa evalúa las siguientes condiciones por cada artículo:

1. **Si el $\text{Stock Actual} < \text{Stock Mínimo}$:** 
$$\text{Cantidad a Pedir} = \text{Stock Mínimo} - \text{Stock Actual}$$


2. **Si el $\text{Stock Actual} \ge \text{Stock Mínimo}$:** 
$$\text{Cantidad a Pedir} = 0$$



---

## 📂 Estructura del Código

El archivo `Problema_3_inventario.py` se compone de los siguientes módulos:

* `calcular_cantidad_a_pedir(stock_actual, stock_minimo)`: Determina la cantidad exacta a solicitar.
* `generar_informe_pedidos(inventario)`: Itera la matriz de datos, invoca la lógica de negocio y formatea la tabla de resultados en consola.
* `main()`: Inicializa el conjunto de datos de prueba y coordina la ejecución controlada del programa.

---

## 🚀 Ejecución y Requisitos

### Requisitos

* Python 3.x instalado.

### Instrucciones

1. Descarga o clona el archivo `Problema_3_inventario.py`.
2. Abre una terminal o consola de comandos en la ruta del archivo.
3. Ejecuta el script con el siguiente comando:
```bash
python Problema_3_inventario.py

```



---

## 🖥️ Ejemplo de Salida en Consola

Al ejecutarse el script con los datos preconfigurados, se visualizará el siguiente informe:

```text
Sistema de Auditoría de Inventarios - Inicializando...

=======================================================
   INFORME DE AUDITORÍA Y REPOSICION DE INVENTARIOS   
=======================================================
Artículo / Producto       | Cantidad a Pedir    
-------------------------------------------------------
Teclados                  | 3                   
Mouse Óptico              | 0                   
Monitor 22 Pulgadas       | 4                   
Impresoras                | 0                   
Memorias USB              | 12                  
=======================================================

```
