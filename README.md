# Fundamentos de POO (Python)

Proyecto: `fundamentos_poo` (desarrollado por Alejandro Gonzalo)

## 🧩 Resumen general

- Aplicación educativa de Programación Orientada a Objetos.
- Estructura modular con 3 paquetes y un archivo de entrada.
- Objetivo: demostrar herencia, encapsulación, especialización de clases y validación dinámica de `alive`.

## 📁 Estructura de carpetas

- `main.py` — entrada principal y secuencia de ejecución.
- `seres_vivos/ser_vivo.py` — clase base `SerVivo`.
- `mamiferos/mamifero.py` — subclase `Mamifero` extiende `SerVivo`.
- `personas/persona.py` — subclase `Persona` extiende `Mamifero`.

## 🧠 Clases y herencia

### `SerVivo`
- Atributos: `name`, `specie`, `age`, `habitat`, `alive`.
- Métodos: `eat(food)`, `sleep(sleep)`, `show_info()`.

### `Mamifero` (hereda de `SerVivo`)
- Atributos adicionales: `fur_color`, `warm_blooded=True`.
- Métodos adicionales: `parir()`, override de `eat(food)` (chequea `alive`), `show_info()` agrega `Fur Color`.

### `Persona` (hereda de `Mamifero`)
- Atributos adicionales: `skin_color`, `occupation`, `think=True`.
- Métodos adicionales: `hablar(message)`, `trabajar()`, `show_info()` reusa `SerVivo.show_info()` y agrega `Skin Color` + `Occupation`.

## ▶️ `main.py` (ejemplo de uso)

- Instancia `SerVivo`: `ruperto`.
- Instancia `Mamifero`: `lola`.
- Instancia `Persona`: `jose`.
- Llama `show_info()` en cada uno y separa con saltos de línea.

## 📌 ¿Por qué `Persona` no imprime `Fur Color`?

Inicialmente, `Persona.show_info()` usaba `super().show_info()`, que en la herencia de `Mamifero` imprimía `Fur Color`. 
Después de corrección, `Persona.show_info()` llama directamente a `SerVivo.show_info(self)` y maneja `Skin Color` propio, manteniendo consistencia semántica.

## ✅ Buenas prácticas demostradas

- Encapsulación de atributos y comportamiento.
- Herencia de 3 niveles (base -> mamífero -> persona).
- Reutilización de métodos con `super()` (y exclusión racional de partes heredadas cuando no son semánticas).
- Control de estado (`alive`) para métodos con efecto externo.

## 💡 Recomendaciones de mejora

1. Añadir validaciones de entrada (edad no negativa, strings requeridos, clases bien tipadas).
2. Refactorizar para usar `dataclasses` con `@dataclass` y control de validez en `__post_init__`.
3. Agregar tests automatizados (`pytest`) para clases y métodos.
4. Incluir `README` con diagramas simples de herencia (ASCII o Mermaid).

## 🖥️ Ejecución

```bash
python main.py
```

## 🧾 Salida esperada (al 19-03-2026)

```text
Name: Perro
Specie: Pitbull
Age: 5
Habitat: Casa

Name: Elefante
Specie: Guerrero Psiquico Ancestral
Age: 3
Habitat: Africa
Fur Color: Sin pelaje

Name: Jose
Specie: Humano
Age: 30
Habitat: Haiti
Skin Color: Oscuro
Occupation: Ingeniero Civil
```

## 📌 Observación final (como Alejandro Gonzalo)

Este mini-proyecto provee una base sólida de POO y ofrece un flujo claro de herencia y especialización de objetos. Es un excelente punto de partida para modelar comportamientos de dominio y ampliar hacia validación, persistencia y tests unitarios.
