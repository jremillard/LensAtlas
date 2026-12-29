# Telecentric lens for magnifications around 1, NA 0.1, fourth embodiment

- lens: US4867545A/fourth-embodiment
- source: US4867545A
- example: Fourth embodiment, Tables 7 and 8, in text.md
- type: copying lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: -1
- numerical_aperture: 0.1
- object_field_mm: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for copying or measuring flat things at about their own size, by Dainippon Screen. It is
telecentric on both sides, so the size of the picture hardly changes when the object is a little too
near or too far. The magnification can be set from 0.67 to 1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Numerical aperture at the object 0.1.
- Field: image heights up to 5.
- Image plane at the printed distance, the last thickness.

| position | object distance | d5 | d9 | d14 | magnification |
|---|---|---|---|---|---|
| 1 | 75.97 | 7.6 | 96 | 103.14 | -1.5 |
| 2 | 80.55 | 60.8 | 60.8 | 80.55 | -1 |
| 3 | 103.14 | 96 | 7.6 | 75.97 | -0.67 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.6 | 10 | 1.734/51.1 |  |
| 2 | -154 | 0.4 | air |  |
| 3 | 51 | 18 | 1.620/49.8 |  |
| 4 | -60 | 4 | 1.750/35.2 |  |
| 5 | 40.6 | d5 | air |  |
| 6 | 109 | 2 | 1.624/47.1 |  |
| 7 | 38 | 10 | 1.589/61.2 |  |
| 8 | -38 | 2 | 1.624/47.1 |  |
| 9 | -109 | d9 | air |  |
| 10 | -40.6 | 4 | 1.750/35.2 |  |
| 11 | 60 | 18 | 1.620/49.8 |  |
| 12 | -51 | 0.4 | air |  |
| 13 | 154 | 10 | 1.734/51.1 |  |
| 14 | -103.6 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -1.5 |  | 0.01 | printed | table |
| image_1 | distance from the last surface to the paraxial image | position 1 | 103.14 | mm | 0.5 | printed | table |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | table |
| image_2 | distance from the last surface to the paraxial image | position 2 | 80.55 | mm | 0.5 | printed | table |
| magnification_3 | magnification | position 3 | -0.67 |  | 0.01 | printed | table |
| image_3 | distance from the last surface to the paraxial image | position 3 | 75.97 | mm | 0.5 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: in the third position the patent prints 104.13 for the object distance. The printed
  distances then add up to 362.50, not 361.51 as in the other two. With 103.14, the image distance
  of the first position, the sum is 361.51 and the lens is the first position turned round.
- Stop: not marked. In a telecentric lens of three groups it lies in the middle group.
- The table was read by an AI from the text of the patent and traced before it was taken.
