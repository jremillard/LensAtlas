# Camera lens, 12 elements, 102.0081 mm, f/2.92

- lens: US7133221B2/embodiment-7
- source: US7133221B2
- example: Numerical embodiment 7, table 7 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 59.36 to 102.008
- f_number: 2.92
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from the patent "Lens system and optical device having the same". It has 12
elements with spherical surfaces and one diffractive surface that corrects the color errors. The
focal length is 59.36 to 102.008 mm at f/2.92, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | d7 | d12 | d13 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 102.0081 | infinity | 3.41 | 20.47 | 22 | 7.87 | 39.3173 |
| 2 | 81.42 | 231.477 | 11.85 | 12.03 | 11.86 | 17.26 | 39.3173 |
| 3 | 59.36 | 144.654 | 21.73 | 2.15 | 5 | 25.22 | 39.3173 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.531 | 6.66 | 1.62299 / 58.2 | diffractive, element 1 |
| 2 | -219.065 | 1.69 | air |  |
| 3 | 53.554 | 9 | 1.48749 / 70.2 | element 2 |
| 4 | -77.18 | 1.85 | 1.76182 / 26.5 | element 3 |
| 5 | 334.737 | 0.15 | air |  |
| 6 | 62.354 | 3 | 1.48749 / 70.2 | element 4 |
| 7 | 120.85 | d7 | air |  |
| 8 | 437.638 | 1.4 | 1.83481 / 42.7 | element 5 |
| 9 | 26.341 | 4 | air |  |
| 10 | -92.098 | 1.4 | 1.51742 / 52.4 | element 6 |
| 11 | 29.186 | 3.84 | 1.84666 / 23.8 | element 7 |
| 12 | 226.004 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 713.988 | 4.16 | 1.48749 / 70.2 | element 8 |
| 15 | -42.824 | 8.29 | air |  |
| 16 | 56.648 | 8.36 | 1.7725 / 49.6 | element 9 |
| 17 | -33.585 | 1.6 | 1.76182 / 26.5 | element 10 |
| 18 | 394.039 | d18 | air |  |
| 19 | -75.442 | 7.55 | 1.84666 / 23.8 | element 11 |
| 20 | -25.037 | 1.6 | 1.834 / 37.2 | element 12 |
| 21 | 196.576 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -9.1882E-05 | 1.1917E-07 | -5.6489E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.0081 | mm | 0.408 | printed | Numerical embodiment 7, table 7 in text.md |
| f_2 | focal length | position 2 | 81.42 | mm | 0.326 | printed | Numerical embodiment 7, table 7 in text.md |
| f_3 | focal length | position 3 | 59.36 | mm | 0.237 | printed | Numerical embodiment 7, table 7 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | Numerical embodiment 7, table 7 in text.md; text (paragraph on the figures and expression 1) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces of three positions but no object distances. The object distances of
  positions 2 and 3 are calculated so that the image stays in the same plane; the magnifications
  then are -0.491 and -1.006, and the text gives 1 for the closest object.
- The patent gives the added phase as (2 pi / wavelength) (C_1 h^2 + C_2 h^4 + C_3 h^6). Here C2, C4
  and C6 are these C_1, C_2 and C_3.
- The space behind the aperture is printed in two parts, 2.00 and a changing one (called d14 below
  the table); both count: with their sum all the focal lengths fit.
- The changing space called d19 below the table is d18, between surfaces 18 and 19.
- The table was read by an AI from the text of the patent and traced before it was taken.
