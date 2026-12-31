# Iván Ibáñez Carrasco

[English](README.en.md) · [PDCAhub](https://www.pdcahub.com/) · [Portafolio](https://www.pdcahub.com/portfolio.html) · [Contacto](https://www.pdcahub.com/contact.html)

Soy **ingeniero en mecatrónica y fundador de PDCAhub**. Llevo más de 15 años en calidad y automatización industrial. Hoy desarrollo herramientas de análisis de causa raíz, visión artificial e IA local.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-007C72?style=flat&logo=fastapi&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-1769BC?style=flat&logo=docker&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-27384C?style=flat&logo=linux&logoColor=white)<br>
![Local AI](https://img.shields.io/badge/Local_AI-253347?style=flat&logo=ollama&logoColor=white) ![Computer Vision](https://img.shields.io/badge/Computer_Vision-3851AD?style=flat&logo=opencv&logoColor=white) ![MCP](https://img.shields.io/badge/MCP-6044AD?style=flat&logo=modelcontextprotocol&logoColor=white)<br>
![Industrial Automation](https://img.shields.io/badge/Industrial_Automation-086960?style=flat&logo=nodered&logoColor=white) ![Godot](https://img.shields.io/badge/Godot-396881?style=flat&logo=godotengine&logoColor=white) ![Blender](https://img.shields.io/badge/Blender-B54D07?style=flat&logo=blender&logoColor=white)

## Calidad automotriz

Cuando una pieza defectuosa pasa la inspección, empiezo con tres preguntas. **¿Qué causó el defecto? ¿Por qué no lo detectamos? ¿Qué debe cambiar para que no vuelva a ocurrir?**

- **Análisis de causa raíz.** Organizo la evidencia en torno a esas preguntas y señalo qué datos faltan. El equipo puede dictar sus observaciones en español o inglés y retomarlas en la siguiente revisión.
- **Seguimiento de hallazgos.** Reúno las alertas de distintos sistemas de planta en un tablero. Cada caso muestra la evidencia, quién tiene autoridad para decidir y qué decisión tomó.
- **Auditorías asistidas por IA.** Conecto agentes mediante MCP para consultar criterios de ISO 9001 e IATF 16949 en seis idiomas. La IA propone acciones y el auditor decide si la evidencia justifica el cierre.

Dos productos de PDCAhub son la [calculadora de capacidad Cp/Cpk](https://www.pdcahub.com/products/calc-cpk.html) y el [generador de reportes 8D](https://www.pdcahub.com/products/gen-8d.html).

## Competencias industriales

| Área | Aplicación en planta |
|---|---|
| Calidad de procesos | Analizo la variación con gráficos de control y evalúo la capacidad con Cp y Cpk. |
| Auditoría | Reviso procesos con VDA 6.3 y doy seguimiento a hallazgos de ISO 9001 e IATF 16949. |
| Automatización | Integro sensores, visión artificial y tableros para detectar cambios en la línea de producción. |

### Prueba un gráfico de control

[Descarga el ejemplo de SPC](https://github.com/ingibanezcarrasco/ingibanezcarrasco/raw/refs/heads/main/examples/spc.html) y abre `spc.html` en tu navegador. Si ves el código, guarda la página como archivo HTML. Mueve el diámetro de la pieza 25 y observa cuándo rebasa los límites calculados con las 24 anteriores.

Funciona sin conexión, en español e inglés, con mediciones simuladas. [Ver código](examples/spc.html) · [Método de cálculo del NIST](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm)

## Cómo evalúo la IA local

Probé el buscador que usan mis agentes con **28 preguntas**. La búsqueda híbrida colocó la nota correcta en primer lugar **21 veces**. Al usar BGE para reordenar los 30 fragmentos de cada consulta, acertó **25 veces** y en los 28 casos la nota quedó entre las tres primeras.

![Consultas con la nota correcta en primer lugar. Búsqueda híbrida, 21 de 28. Con BGE, 25 de 28.](assets/search.svg)

Qwen también acertó 25 veces. Elegí BGE porque, una vez cargado, añadió 0,45 s por consulta frente a los 1,2 s de Qwen.

## Visión artificial, diseño 3D y skate

- **Detección de objetos.** Extraigo fotogramas de video, etiqueto ejemplos y entreno modelos YOLO. Comparo precisión, exhaustividad y mAP antes de exportarlos a ONNX.
- **Diseño para fabricación.** A partir de las dimensiones de una rampa de skate, genero el despiece y los planos de corte en SVG, PDF y DXF.
- **Simulación en Godot 4.** Desarrollo un juego de skate y ajusto cómo responden el cuerpo del patinador y la tabla a los movimientos del mando durante cada truco.

Desarrollo con Python, FastAPI, JavaScript y PostgreSQL. Uso Docker en Linux, Ollama para modelos locales y Playwright para probar lo que ve el usuario.

## Actividad en GitHub

[![Contribuciones por semana y días activos en GitHub durante las últimas 12 semanas, incluida la actual](assets/activity-es.svg)](https://github.com/ingibanezcarrasco?tab=overview)

[Ver logros](https://github.com/ingibanezcarrasco?tab=achievements) · [Actualización semanal](https://github.com/ingibanezcarrasco/ingibanezcarrasco/actions/workflows/activity.yml)
