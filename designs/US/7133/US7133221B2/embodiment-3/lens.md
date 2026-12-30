# Camera lens, 10 elements, 62.23951 mm, f/2.89

- lens: US7133221B2/embodiment-3
- source: US7133221B2
- example: Numerical embodiment 3, table 3 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 62.23951
- f_number: 2.89
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from the patent "Lens system and optical device having the same". It has 10
elements with spherical surfaces and one diffractive surface that corrects the color errors. The
focal length is 62.23951 mm at f/2.89.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.396 | 4.11 | 1.7495 / 35.3 | diffractive, element 1 |
| 2 | -1624.249 | 0.15 | air |  |
| 3 | 23.335 | 3.88 | 1.48749 / 70.2 | element 2 |
| 4 | -97.857 | 2.31 | 1.58144 / 40.8 | element 3 |
| 5 | 15.382 | 3.15 | air |  |
| 6 | infinity | 6.54 | air | stop |
| 7 | -15.645 | 4.41 | 1.72151 / 29.2 | element 4 |
| 8 | 246.091 | 3.58 | 1.48749 / 70.2 | element 5 |
| 9 | -20.794 | 0.15 | air |  |
| 10 | 2069.848 | 5.2 | 1.7495 / 35.3 | element 6 |
| 11 | -39.113 | 2.07 | air |  |
| 12 | 626.291 | 3.76 | 1.60311 / 60.6 | element 7 |
| 13 | -149.414 | 3.57 | air |  |
| 14 | -31.407 | 2.81 | 1.804 / 46.6 | element 8 |
| 15 | -29.046 | 3.64 | air |  |
| 16 | -44.675 | 2.03 | 1.58144 / 40.8 | element 9 |
| 17 | 44.675 | 6.08 | air |  |
| 18 | 69.611 | 5.51 | 1.7495 / 35.3 | element 10 |
| 19 | -122.794 | 10.9283 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.0002478 | 1.9162E-07 | -5.3661E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 62.23951 | mm | 0.249 | printed | Numerical embodiment 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (C_1 h^2 + C_2 h^4 + C_3 h^6). Here C2, C4
  and C6 are these C_1, C_2 and C_3.
- The table is for an object at infinity. For near objects the patent prints other spaces without
  the object distance: focal length 38.4, d6 = 2.64, d11 = 5.96, d13 = 132.48; focal length 47.48,
  d6 = 4.53, d11 = 4.08, d13 = 68.95. These focal lengths follow from the table too, within 0.2 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
