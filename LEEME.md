# Larry Productions — propuesta local

Esta versión parte de `MI PC/perfil-itch/CSS-Primula-enmarcada.txt` y `HTML-Primula-enmarcada.txt`. Los originales se conservaron. No se publicó ningún cambio ni se modificó la cuenta de itch.io.

## Archivos

- `vista-previa.html`: abrir en un navegador; utiliza las copias de recursos en `media`. Primula se muestra desde el GIF original en bucle, sin mezclarlo con la imagen estática.
- `vista-previa-publica.html`: misma propuesta con las imágenes y enlaces públicos del HTML entregable. Necesita conexión.
- `CSS-Larry-Productions.txt`: contenido para **Edit theme → Custom CSS**. 5009 caracteres de un máximo de 5120.
- `HTML-Larry-Productions.txt`: contenido para **Edit profile → Profile → <>**. 3929 caracteres de un máximo de 5000.
- `perfil.css`: copia del CSS para las vistas previas.
- `preparar.py`: genera los entregables desde los originales y copia sus recursos, sin alterarlos.

La página mantiene el inglés del perfil existente. Todas las clases propias empiezan por `custom-`. El botón Explore games dirige a la colección pública, sin anclas internas. El video Atack se abre desde su portada o botón: el HTML pegable no depende de que itch.io permita elementos de video.

## Decisiones de contenido

Larry Productions es la identidad principal. Nicolás Cañete / Jonel Smis aparece como fundador. Por confirmación del usuario, Black Sun, Junk Pilgrim y Deer se presentan como trabajos y colaboraciones de Jonel Smis, no como producciones del estudio. Se conservan TheLagger y Ristence en los créditos. Primula queda identificada como obra personal del fundador y su uso como apertura sigue siendo provisional. No se incluyó información de proyectos en desarrollo.

## Verificaciones del 16 de diciembre de 2026

- La página pública `https://larry-productions.itch.io/` carga y muestra Larry_Productions como encabezado; el contenido central aún presenta a Jonel Smis con la composición anterior. La revisión vertical enmarcada no está aplicada allí.
- El GIF público `https://nicolascanete.github.io/Jonel_Smis_Portfolio/video/primula-loop.gif` carga con dimensiones 640 × 360. La copia local tiene 39 fotogramas y loop=0 (bucle infinito). No se compararon los bytes públicos con los locales.
- Las cinco imágenes del HTML público cargaron correctamente en el navegador. Las portadas públicas proceden de las miniaturas ya usadas por el perfil; la vista local usa los archivos de mayor resolución disponibles. Por ello el encuadre de Deer puede variar entre ambas versiones. El CSS contiene las imágenes sin recortarlas ni estirarlas.
- Se revisaron la composición completa de escritorio y la vista móvil de 390 px. No hubo desbordamiento horizontal en las mediciones.
- La vista local ofrece un enlace para comprobar la alternativa estática. Se verificó que sustituye el GIF por la ilustración estática cuando se solicita movimiento reducido. El CSS de entrega respeta `prefers-reduced-motion`; no se cambió la preferencia del sistema operativo.
- El premio de Black Sun aparece en los resultados oficiales: https://itch.io/jam/spooky-game-jam-26 (Best Art Direction → Winner: Black Sun).

La vista previa reproduce el contenido personalizado, no toda la interfaz de itch.io ni su sanitizador. La colección nativa de itch.io puede aparecer debajo según la configuración existente. Antes de considerar final una futura publicación habrá que revisar cómo itch.io procesa el HTML/CSS y su interacción con el tema. No se realizó esa publicación.

## Identidad y cuenta

El subdominio de estudio `larry-productions.itch.io` ya está activo; no hace falta cambiarlo para usar esta propuesta. Su mera existencia no acredita si hubo una migración o si son cuentas separadas.

Las opciones a evaluar antes de cualquier cambio de configuración son: conservar la cuenta y URL actuales y cambiar solo la presentación; ajustar el nombre visible si se desea otra escritura de la marca; o mantener una cuenta separada para el estudio si se necesita separar la gestión personal. Cambiar el subdominio no aporta una ventaja evidente aquí. Cualquier cambio de URL o cuenta exige comprobar previamente sus efectos en los juegos y enlaces con la configuración real y la documentación vigente; esta entrega no asume migraciones ni redirecciones.

## Aplicación futura, solo tras autorización

Guardar primero una copia del HTML y CSS públicos actuales. Pegar cada TXT completo en su campo correspondiente, sin etiquetas adicionales. Verificar el resultado de escritorio/móvil, imágenes, bucle, preferencia de movimiento reducido, créditos y enlaces después del procesamiento de itch.io. No se deben pegar los HTML completos de vista previa en el perfil.
