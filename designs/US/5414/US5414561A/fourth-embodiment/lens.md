# Telecentric lens for magnifications 0.5 to 2, fourth embodiment

- lens: US5414561A/fourth-embodiment
- source: US5414561A
- example: Fourth embodiment, Tables 8 and 9, in text.md
- type: copying lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: -1
- numerical_aperture: 0.055
- object_field_mm: 10.0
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
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Numerical aperture at the object 0.055.
- Field: object heights up to 5.
- Image plane at the printed distance, the last thickness.

| position | object distance | d5 | d9 | d14 | magnification |
|---|---|---|---|---|---|
| 1 | 130.401 | 9.62 | 163.427 | 182.163 | -0.5 |
| 2 | 182 | 60.805 | 60.805 | 182 | -1 |
| 3 | 182.123 | 163.429 | 9.5 | 130.559 | -2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109 | 10 | 1.71300/54.0 |  |
| 2 | -136.39 | 0.4 | air |  |
| 3 | 47.4 | 18 | 1.61025/56.7 |  |
| 4 | -64.3 | 4 | 1.74950/35.2 |  |
| 5 | 38 | d5 | air |  |
| 6 | -73 | 2 | 1.52944/51.7 |  |
| 7 | 31.5 | 10 | 1.60717/40.4 |  |
| 8 | -31.5 | 2 | 1.52944/51.7 |  |
| 9 | 73 | d9 | air |  |
| 10 | -38 | 4 | 1.74950/35.2 |  |
| 11 | 64.3 | 18 | 1.61025/56.7 |  |
| 12 | -47.4 | 0.4 | air |  |
| 13 | 136.39 | 10 | 1.71300/54.0 |  |
| 14 | -109 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.5 |  | 0.01 | printed | table |
| image_1 | distance from the last surface to the paraxial image | position 1 | 182.163 | mm | 0.7 | printed | table |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | table |
| image_2 | distance from the last surface to the paraxial image | position 2 | 182 | mm | 0.7 | printed | table |
| magnification_3 | magnification | position 3 | -2 |  | 0.01 | printed | table |
| image_3 | distance from the last surface to the paraxial image | position 3 | 130.559 | mm | 0.7 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-numbers printed for the positions, on the image side: 4.546, 9.091, 18.182. Largest object
  heights: 5, 5, 2.5.
- Stop: not marked. In a telecentric lens of three groups it lies in the middle group.
- The table was read by an AI from the text of the patent and traced before it was taken.
