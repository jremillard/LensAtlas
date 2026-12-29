# Telecentric lens for magnifications 0.5 to 2, sixth embodiment

- lens: US5414561A/sixth-embodiment
- source: US5414561A
- example: Sixth embodiment, Tables 12 and 13, in text.md
- type: copying lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- magnification: -1
- numerical_aperture: 0.06
- object_field_mm: 20.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for measuring or copying flat things, by Dainippon Screen. It is telecentric on both sides,
so the size of the picture hardly changes when the object is a little too near or too far. Moving
the middle group, and object and image, changes the magnification.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.06.
- Field: object heights up to 10.
- Image plane at the printed distance, the last thickness.

| position | object distance | d6 | d10 | d16 | magnification |
|---|---|---|---|---|---|
| 1 | 32.11 | 15.15 | 242.79 | 138.085 | -0.5 |
| 2 | 83.607 | 40.16 | 166.75 | 137.618 | -0.667 |
| 3 | 123.617 | 90.45 | 90.45 | 123.618 | -1 |
| 4 | 137.558 | 166.76 | 40.08 | 83.737 | -1.5 |
| 5 | 138.085 | 242.79 | 15.15 | 32.11 | -2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1000 | 8 | 1.67790/55.6 |  |
| 2 | -48.5 | 3 | 1.74950/35.2 |  |
| 3 | -105.5 | 0.5 | air |  |
| 4 | 200 | 3 | 1.74950/35.2 |  |
| 5 | 60 | 8 | 1.67790/55.6 |  |
| 6 | -262 | d6 | air |  |
| 7 | -107.55 | 2 | 1.52682/51.1 |  |
| 8 | 49.5 | 8 | 1.60717/40.4 |  |
| 9 | -49.5 | 2 | 1.52682/51.1 |  |
| 10 | 107.55 | d10 | air |  |
| 11 | 262 | 8 | 1.67790/55.6 |  |
| 12 | -60 | 3 | 1.74950/35.2 |  |
| 13 | -200 | 0.5 | air |  |
| 14 | 105.5 | 3 | 1.74950/35.2 |  |
| 15 | 48.5 | 8 | 1.67790/55.6 |  |
| 16 | 1000 | d16 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.5 |  | 0.01 | printed | table |
| image_1 | distance from the last surface to the paraxial image | position 1 | 138.085 | mm | 0.7 | printed | table |
| magnification_2 | magnification | position 2 | -0.667 |  | 0.01 | printed | table |
| image_2 | distance from the last surface to the paraxial image | position 2 | 137.618 | mm | 0.7 | printed | table |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | table |
| image_3 | distance from the last surface to the paraxial image | position 3 | 123.618 | mm | 0.7 | printed | table |
| magnification_4 | magnification | position 4 | -1.5 |  | 0.01 | printed | table |
| image_4 | distance from the last surface to the paraxial image | position 4 | 83.737 | mm | 0.7 | printed | table |
| magnification_5 | magnification | position 5 | -2 |  | 0.01 | printed | table |
| image_5 | distance from the last surface to the paraxial image | position 5 | 32.11 | mm | 0.7 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-numbers printed for the positions, on the image side: 4.167, 5.556, 8.333, 12.5, 16.667. Largest
  object heights: 10, 10, 10, 7, 5.
- Stop: not marked. In a telecentric lens of three groups it lies in the middle group.
- The table was read by an AI from the text of the patent and traced before it was taken.
