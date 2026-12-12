# Generador de contraseñas seguras

**Integrantes**

- Steven Mendieta

**Asignatura** — Lógica de programación  
**Fecha** — 12 de diciembre de 2026

## Objetivo del sistema

Generar contraseñas en la computadora del usuario según la longitud y los tipos de caracteres que admite cada servicio. El programa permite crear una clave distinta para cada cuenta sin tener que inventar una variación de una contraseña anterior.

## Funcionalidades

- Acepta una longitud de 15 a 64 caracteres, incluidos ambos extremos.
- Pregunta por separado si se desean minúsculas, mayúsculas, números y símbolos. Acepta tanto mayúsculas como minúsculas en las respuestas.
- Si una respuesta es inválida, repite esa pregunta. Si se rechazan los cuatro tipos, vuelve a empezar la selección.
- Incluye al menos un carácter de cada tipo elegido, completa la longitud solicitada y mezcla los caracteres con el módulo `secrets`.
- Muestra la contraseña en la consola y espera que el usuario presione Enter para terminar.

## Ejecución

Con Python 3.8 o posterior, abre una terminal en la carpeta del proyecto y ejecuta el siguiente comando. El programa solo utiliza la biblioteca estándar.

```bash
python main.py
```

Si tu equipo reconoce Python como `python3`, usa ese comando en lugar de `python`.

Por ejemplo, si un sitio permite letras y números pero rechaza los símbolos, escribe `20` y responde en orden `s`, `s`, `s`, `n`. Obtendrás 20 caracteres con al menos una minúscula, una mayúscula y un número.

## Estructuras de datos y funciones

| Estructura | Uso en el programa |
| --- | --- |
| Tupla `LIMITES` | Contiene los límites fijos de longitud que consultan las funciones de entrada y generación. |
| Diccionario `TIPOS` | Relaciona cada opción con los caracteres correspondientes de `string`. |
| Lista `elegidos` | Guarda los conjuntos de caracteres que el usuario acepta. |
| Lista `resultado` | Permite agregar y mezclar caracteres antes de unirlos en una cadena. |

`main()` coordina el proceso. Primero llama a `pedir_longitud()`. Luego, `elegir_tipos()` recorre el diccionario con un ciclo `for` y llama a `preguntar_tipo()` para cada opción. Los condicionales deciden qué opciones guardar. Por último, `generar_contrasena()` recibe la longitud y la lista, completa la clave con un ciclo `while` y la devuelve a `main()` para mostrarla.

## Diagramas

- [Diagrama de flujo de la funcionalidad](diagrama%20de%20funcionalidad.svg)
- [Diagrama de arquitectura y relación entre funciones](diagrama%20de%20la%20arquitectura.svg)


## Pruebas y resultados

Para repetir las pruebas, ejecuta el siguiente comando desde la carpeta del proyecto.

```bash
python -m unittest -v
```

Se probaron las 15 selecciones posibles de uno o más tipos de caracteres con cada una de las 50 longitudes admitidas. En los 750 casos, la clave tuvo la longitud solicitada, incluyó todos los tipos elegidos y excluyó los demás. También se comprobaron las respuestas inválidas, la selección vacía y las longitudes fuera de rango.

Con un solo tipo seleccionado, todos los caracteres pertenecieron a ese conjunto. Al combinar varios tipos, se mantuvo la longitud y apareció al menos un carácter de cada conjunto. Estas pruebas verifican las reglas de composición. No miden la resistencia de una contraseña ante ataques.

## Alcance y limitaciones

El programa funciona sin conexión y no escribe contraseñas en archivos. La clave queda visible en la consola incluso después de pulsar Enter. Conviene usarlo en privado y evitar compartir capturas de la pantalla.

El usuario debe comprobar qué caracteres acepta el sitio. La opción de símbolos incluye toda la puntuación ASCII y no permite excluir símbolos individuales. Una mejora futura sería permitir esas exclusiones para adaptar el resultado a servicios con restricciones específicas.
