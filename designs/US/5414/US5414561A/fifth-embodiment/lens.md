# Telecentric lens for magnifications 0.5 to 2, fifth embodiment

- lens: US5414561A/fifth-embodiment
- source: US5414561A
- example: Fifth embodiment, Tables 10 and 11, in text.md
- type: copying lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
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
| 1 | 90.522 | 41.14 | 191.71 | 141.642 | -0.5 |
| 2 | 141.6 | 90.9 | 90.9 | 141.614 | -1 |
| 3 | 141.642 | 191.711 | 41.14 | 90.521 | -2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -500 | 8 | 1.67790/55.6 |  |
| 2 | -45.7 | 3 | 1.74950/35.2 |  |
| 3 | -96 | 0.5 | air |  |
| 4 | 162.5 | 3 | 1.74950/35.2 |  |
| 5 | 57.3 | 8 | 1.67790/55.6 |  |
| 6 | -400 | d6 | air |  |
| 7 | -71.7 | 2 | 1.52682/51.1 |  |
| 8 | 33 | 8 | 1.60717/40.4 |  |
| 9 | -33 | 2 | 1.52682/51.1 |  |
| 10 | 71.7 | d10 | air |  |
| 11 | 400 | 8 | 1.67790/55.6 |  |
| 12 | -57.3 | 3 | 1.74950/35.2 |  |
| 13 | -162.5 | 0.5 | air |  |
| 14 | 96 | 3 | 1.74950/35.2 |  |
| 15 | 45.7 | 8 | 1.67790/55.6 |  |
| 16 | 500 | d16 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.5 |  | 0.01 | printed | table |
| image_1 | distance from the last surface to the paraxial image | position 1 | 141.642 | mm | 0.7 | printed | table |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | table |
| image_2 | distance from the last surface to the paraxial image | position 2 | 141.614 | mm | 0.7 | printed | table |
| magnification_3 | magnification | position 3 | -2 |  | 0.01 | printed | table |
| image_3 | distance from the last surface to the paraxial image | position 3 | 90.521 | mm | 0.7 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-numbers printed for the positions, on the image side: 4.167, 8.333, 16.667. Largest object
  heights: 10, 10, 5.
- Stop: not marked. In a telecentric lens of three groups it lies in the middle group.
- The table was read by an AI from the text of the patent and traced before it was taken.
