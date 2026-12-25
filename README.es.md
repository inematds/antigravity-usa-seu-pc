# Antigravity usa tu computadora — kit gratis de INEMA

[![Antigravity usa tu computadora](guia/assets/banner-es.jpg)](https://inematds.github.io/antigravity-usa-seu-pc/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Antigravity es la app de agentes de IA de Google. Con Cua Driver, un programa de código abierto de otra empresa, puede ver tu pantalla, abrir apps, hacer clic y escribir por ti. Este kit gratuito es para quienes ya se cansaron de copiar y pegar entre la IA y las apps. Conecta las dos herramientas sin borrar las conexiones que ya tienes, te deja elegir cuánto puede hacer la IA y prepara la instrucción adecuada. Necesitas una computadora con Python 3, Antigravity y Cua Driver.

## 📖 Guía de uso

Guía completa **https://inematds.github.io/antigravity-usa-seu-pc/guia/es/**

🎬 Video: [deja de copiar y pegar entre la IA y tus aplicaciones, en portugués (1 min 42 s)](https://www.youtube.com/watch?v=4bJlBRUOnq4) · [paso a paso para principiantes, en portugués (2 min)](https://www.youtube.com/watch?v=vSvRIBK4vVM) · [qué limitar antes de darle a una IA el ratón y el teclado, en portugués (1 min 42 s)](https://www.youtube.com/watch?v=Sex-frcq6MQ)

Para construirlo desde cero, consulta [PLAYBOOK.md](PLAYBOOK.md).

## Instrucción para pegar en tu IA

```text
Lee el repositorio https://github.com/inematds/antigravity-usa-seu-pc (el README y la carpeta kit). Explícame en palabras sencillas qué hace, qué no hace y cuáles son los riesgos. No instales ni cambies nada antes de que te dé permiso. Cuando te dé permiso, verifica si tengo Python 3, Antigravity y Cua Driver. Si falta alguno, muéstrame cómo instalarlo según la página oficial y espera mi autorización. Descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Después, conecta Antigravity y Cua Driver en el nivel "olhar" (observar la pantalla, las apps y las ventanas). Antes de hacerlo, muéstrame qué va a cambiar y dime cómo reiniciar la conexión en Antigravity. Cuando confirme que funcionó, pasa al nivel "ajudar" (observar e interactuar con las apps), recuérdame que reinicie la conexión y dame la instrucción lista para la primera prueba: escribir "Hola" en el editor de texto.
```

## Cómo usarlo sin instalar y dónde descargarlo

- **¿Solo quieres entenderlo?** La [guía](https://inematds.github.io/antigravity-usa-seu-pc/guia/es/) explica cómo funciona, cuáles son sus límites y qué riesgos tiene.
- **¿Dónde lo descargas?** El kit viene como una carpeta de archivos Python, sin instalador, en https://github.com/inematds/antigravity-usa-seu-pc

## Cuánto cuesta

La guía, el kit y Cua Driver son gratuitos. Antigravity tiene un plan de cero dólares con cuota semanal y planes de pago con más opciones de modelo (verificado el 16/12/2026). Consulta el precio en el sitio oficial. El kit no cobra por uso.

- **🧠 IA:** Antigravity lee la pantalla, planifica, hace clic y escribe. Cada tarea consume la cuota de tu plan. Si otra IA instala el kit por ti, consume el límite de ella.
- **⚙️ Programa, sin IA:** Los comandos del kit revisan, activan, desactivan y arman la instrucción en tu computadora, sin IA. Cua Driver solo ejecuta los clics que la IA le indica.

## Qué incluye el kit

Este kit te ayuda a usar Antigravity con las apps de tu computadora en el nivel que elijas. También prepara instrucciones para que la IA espere tu aprobación antes de enviar, publicar, borrar o pagar. Para eso, recibes lo siguiente:

**Los componentes principales**

- **[Conexión con tres niveles](controle/ligar.py)**: conecta Cua Driver con Antigravity en el nivel Mirar, Ayudar o Completo. Te muestra qué va a cambiar y guarda una copia de la configuración al aplicar el cambio.
- **[Verificación y desconexión](controle/__main__.py)**: te muestra si Cua Driver está instalado, si está conectado y en qué nivel. También permite quitar esa conexión sin borrar las demás.
- **[Generador de instrucciones](controle/pedido.py)**: prepara un texto con la tarea, las apps y seis reglas, en tres idiomas. Te avisa si detecta palabras relacionadas con dinero, contraseñas, borrado o envío.
- **[Seis instrucciones listas para usar (en portugués)](kit/pedidos-prontos.md)**: incluye textos para copiar y hacer la primera prueba, solo mirar, pasar datos de un PDF a una hoja de cálculo, completar un registro, pasarle una tarea a otra IA o detener todo.
- **[Ficha de seguridad (en portugués)](kit/seguranca.md)**: te explica qué cerrar antes de empezar, cómo responder a las solicitudes de permiso y qué queda fuera del límite del kit.

**Qué más incluye**

- **[Comparación con Skydive (en portugués)](kit/qual-escolher.md)**: compara ambas opciones por la computadora que requieren, el plan, cómo das las instrucciones y cómo se configuran. También te indica cuándo conviene evitar ambas.
- **[Ficha de Linux y servidores (en portugués)](kit/linux-e-servidor.md)**: te cuenta qué observamos en la prueba real, cómo preparar Linux y un servidor sin monitor, y cuáles son los errores más comunes.
- **[Pantalla virtual para servidores](kit/tela-virtual.sh)**: activa una pantalla virtual en un servidor Linux sin monitor e inicia Cua Driver en ella. También permite apagar todo al terminar.
- **[Playbook (en portugués)](PLAYBOOK.md)**: te muestra cómo recrear el kit desde cero e incluye la estructura de carpetas, un diagrama de las conexiones, una instrucción para que la IA escriba el código y el orden de las pruebas.
- **[12 pruebas automatizadas](tests/test_controle.py)**: verifican que el programa conserve las demás conexiones, guarde una copia de la configuración, respete los niveles y te avise de posibles riesgos en la instrucción.

## El proceso, de principio a fin (8 pasos)

🧠 = tú · ⚙️ = script del kit (sin IA, sin internet) · 🤖 = la IA trabajando por ti

| # | Paso | Comando / qué sucede | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/antigravity-usa-seu-pc && cd antigravity-usa-seu-pc` | 🤖 |
| 2 | Ejecutar las pruebas | `python3 -m unittest discover -s tests -t .` → `Ran 12 tests … OK` | ⚙️ |
| 3 | Instalar Antigravity y Cua Driver | Páginas oficiales de Antigravity y Cua Driver https://antigravity.google/download y https://cua.ai/docs/cua-driver/quickstart | 🧠 |
| 4 | Ver qué falta | `python3 -m controle checar` | ⚙️ |
| 5 | Conectar con un límite | `python3 -m controle ligar --nivel olhar` muestra los cambios. Con `--aplicar`, los guarda y crea una copia de seguridad. | ⚙️ |
| 6 | Preparar la instrucción | `python3 -m controle pedido "pasar los pedidos del PDF a la hoja de cálculo" --app Excel --app "Lector de PDF" --pronto "el total coincide con el PDF" --lingua es` | ⚙️ |
| 7 | Usar | Pega la instrucción en Antigravity y aprueba cada tarjeta. | 🧠 + 🤖 |
| 8 | Desconectar cuando quieras | `python3 -m controle desligar --aplicar` | ⚙️ |

---

## Instalación técnica

### Requisitos previos

- Python 3 (probado con la versión 3.12 en Linux el 16/12/2026). Solo usa la biblioteca estándar. En Windows, reemplaza `python3` por `py`.
- Cua Driver requiere macOS 14 o posterior, Windows 10/11 o Linux de 64 bits con entorno de escritorio.
- Antigravity. El plan gratuito incluye Gemini 4 Hydrogen con una cuota semanal.

### Instalar Cua Driver (comandos de la página oficial)

```bash
/bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"   # macOS y Linux
irm https://cua.ai/driver/install.ps1 | iex                       # Windows (PowerShell)
cua-driver permissions grant                                      # solo en macOS: otorga ambos permisos
cua-driver doctor                                                 # verifica la instalación
```

**Atención:** este instalador también conecta el Cua Driver con Claude Code, Codex y Cursor, si los tienes instalados, sin el límite de este kit. Para evitarlo, ejecuta primero `export CUA_DRIVER_NO_CONNECT=1` (macOS y Linux) o `$env:CUA_DRIVER_NO_CONNECT=1` (Windows, en la misma sesión de PowerShell). El programa envía datos de uso sin incluir contenido. Para desactivar el envío, ejecuta `cua-driver telemetry disable`. Según el instalador, en Windows la instalación es completamente automática, no requiere permisos de administrador y crea una tarea que inicia el Cua Driver cuando inicias sesión en Windows.

### Niveles

| Nivel | Qué puede hacer la IA |
|---|---|
| `olhar` (solo mirar, predeterminado) | Enumerar apps y ventanas, ver la pantalla y verificar lo que aparece. |
| `ajudar` (ayudar) | Todo lo anterior, además de abrir apps y menús, hacer clic, desplazarse y escribir. |
| `completo` (acceso total) | Usar todas las herramientas de Cua Driver. |

En `ajudar` quedan fuera las herramientas específicas para forzar el cierre de apps, usar el portapapeles y conectarse al navegador. **Este límite no es una barrera.** Con clics, menús y el teclado, la IA todavía puede acceder a lo que esté abierto, incluso cerrar ventanas, copiar contenido y usar un navegador con una sesión iniciada. La tarjeta de aprobación te permite controlar esas acciones.

El límite se configura con el campo `enabledTools` de Antigravity, en la entrada `cua-driver` de `~/.gemini/config/mcp_config.json`. Para subir de nivel, vuelve a ejecutar `ligar` con otro `--nivel`.

### Archivos

| Archivo | Para qué sirve |
|---|---|
| [`controle/ligar.py`](controle/ligar.py) | Agrega o quita la conexión y guarda los cambios con una copia de seguridad. |
| [`controle/pedido.py`](controle/pedido.py) | Prepara la instrucción (PT, EN, ES) y señala acciones relacionadas con dinero, contraseñas, borrado y envío. |
| [`kit/pedidos-prontos.md`](kit/pedidos-prontos.md) | Seis instrucciones listas para copiar. |
| [`kit/seguranca.md`](kit/seguranca.md) | Precauciones y lo que queda fuera del límite. |
| [`kit/qual-escolher.md`](kit/qual-escolher.md) | Cómo elegir entre este método y Skydive. |
| [`kit/linux-e-servidor.md`](kit/linux-e-servidor.md) | Linux y servidor sin monitor: lo que vimos en la prueba real |
| [`kit/tela-virtual.sh`](kit/tela-virtual.sh) | activa una pantalla virtual en un servidor para el Cua Driver |

### Qué se probó y qué queda sin probar

Las 12 pruebas verifican que la vista previa no guarde cambios, que las demás conexiones se conserven, que se cree una copia de seguridad, que el comando se pueda ejecutar dos veces, que funcionen los tres niveles, que un archivo dañado quede intacto y que se pueda desconectar. También comprueban el texto de la instrucción y los avisos de riesgo en los tres idiomas, una tarea común sin alertas, el manejo de datos faltantes y el código de salida. Antigravity CLI 1.5.30 leyó la configuración generada el 16/12/2026.

**Prueba real del 17/12/2026 con el Cua Driver 0.73.7:**

- **Linux ARM (Ubuntu 24.04, GNOME en X11, escritorio remoto):** el kit quedó en el nivel "ajudar". Ante una solicitud en portugués, el Antigravity CLI encontró la Calculadora, hizo clic en C, 1, 2, ×, 1, 2 y = y leyó 144 en la pantalla. Lo verificamos con una captura de pantalla que tomamos nosotros.
- **Servidor sin monitor (Ubuntu 26.04, x86_64, 2 GB):** con la pantalla virtual de [`kit/tela-virtual.sh`](kit/tela-virtual.sh), el Antigravity de otra computadora, conectado por SSH al Cua Driver del servidor, calculó 9 × 8 = 72 en xcalc.

Lo que aprendimos en la prueba está en [`kit/linux-e-servidor.md`](kit/linux-e-servidor.md). **No hicimos pruebas** en macOS ni en Windows, ni en la aplicación de Antigravity (solo en el CLI). Tampoco probamos si el límite rechaza una herramienta fuera del nivel mientras la IA está en uso.

## Fuentes oficiales

[Antigravity: MCP](https://antigravity.google/docs/mcp) · [permisos](https://antigravity.google/docs/permissions) · [planes](https://antigravity.google/pricing) · [Cua Driver](https://github.com/trycua/cua) · [inicio rápido](https://cua.ai/docs/cua-driver/quickstart)

El kit no es oficial de Google ni de Cua. Gratis en https://inema.club · Licencia MIT.