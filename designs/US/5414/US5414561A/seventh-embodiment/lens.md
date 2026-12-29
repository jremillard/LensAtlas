# Telecentric lens for magnifications 0.25 to 4, seventh embodiment

- lens: US5414561A/seventh-embodiment
- source: US5414561A
- example: Seventh embodiment, Tables 14 and 15, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- magnification: -1
- numerical_aperture: 0.035
- object_field_mm: 10.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for measuring or copying flat things, by Dainippon Screen. It is telecentric on both sides,
so the size of the picture hardly changes when the object is a little too near or too far. Moving
the middle group, and object and image, changes the magnification. It covers the magnifications from
0.25 to 4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Numerical aperture at the object 0.035.
- Field: object heights up to 5.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 | d7 | d10 | magnification |
|---|---|---|---|---|---|
| 1 | 140.019 | 55.08 | 241.247 | 144.873 | -0.25 |
| 2 | 199.204 | 67.4 | 141.803 | 172.813 | -0.5 |
| 3 | 198.3 | 92.3 | 92.3 | 198.32 | -1 |
| 4 | 172.813 | 141.803 | 67.4 | 199.207 | -2 |
| 5 | 144.87 | 241.268 | 55.1 | 139.989 | -4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96 | 3 | 1.74000/31.7 |  |
| 2 | 30.2 | 11 | 1.67790/50.7 |  |
| 3 | -150 | d3 | air |  |
| 4 | -39 | 1.2 | 1.54814/45.9 |  |
| 5 | 18.3 | 7 | 1.62588/35.6 |  |
| 6 | -18.3 | 1.2 | 1.54814/45.9 |  |
| 7 | 39 | d7 | air |  |
| 8 | 150 | 11 | 1.67790/50.7 |  |
| 9 | -30.2 | 3 | 1.74000/31.7 |  |
| 10 | -96 | d10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.25 |  | 0.01 | printed | table |
| image_1 | distance from the last surface to the paraxial image | position 1 | 144.873 | mm | 0.7 | printed | table |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.01 | printed | table |
| image_2 | distance from the last surface to the paraxial image | position 2 | 172.813 | mm | 0.7 | printed | table |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | table |
| image_3 | distance from the last surface to the paraxial image | position 3 | 198.32 | mm | 0.7 | printed | table |
| magnification_4 | magnification | position 4 | -2 |  | 0.01 | printed | table |
| image_4 | distance from the last surface to the paraxial image | position 4 | 199.207 | mm | 0.7 | printed | table |
| magnification_5 | magnification | position 5 | -4 |  | 0.01 | printed | table |
| image_5 | distance from the last surface to the paraxial image | position 5 | 139.989 | mm | 0.7 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-numbers printed for the positions, on the image side: 8.741, 10, 14.286, 28.571, 57.143. Largest
  object heights: 20, 10, 5, 5, 5.
- Stop: not marked. In a telecentric lens of three groups it lies in the middle group.
- The table was read by an AI from the text of the patent and traced before it was taken.
