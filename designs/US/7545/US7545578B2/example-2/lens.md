# Zoom projection lens, 12 elements, 16.69 to 24.72 mm, f/1.95 to 2.59

- lens: US7545578B2/example-2
- source: US7545578B2
- example: Numerical Example 2 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.69 to 24.72
- f_number: 1.95 to 2.59
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 12 elements and 2 aspheric surfaces. The focal length is 16.69 to 24.72 mm at f/1.95 to 2.59.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d8 | d10 | d13 | d16 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.69 | 2100 | 1.95 | 15.44 | 42.73 | 4.16 | 2.58 | 4.75 | 10.14536 |
| 2 | 24.72 | 2100 | 2.59 | 0.7 | 27.78 | 14.14 | 5.17 | 21.86 | 10.13874 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.97 | 1.9 | 1.7495 / 35.3 | element 1 |
| 2 | 18.25 | 6.25 | air |  |
| 3 | 60 | 2.8 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 24.63 | 9.96 | air | asphere |
| 5 | -24.76 | 1.5 | 1.60311 / 60.6 | element 3 |
| 6 | 181.14 | 3.83 | air |  |
| 7 | 1035.79 | 6.27 | 1.60342 / 38 | element 4 |
| 8 | -33.35 | d8 | air |  |
| 9 | 102.51 | 3.12 | 1.834 / 37.2 | element 5 |
| 10 | -247.75 | d10 | air |  |
| 11 | 38.6 | 4.03 | 1.5168 / 64.2 | element 6 |
| 12 | -558.66 | 12.1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 280.34 | 1 | 1.834 / 37.2 | element 7 |
| 15 | 19.9 | 5.33 | 1.48749 / 70.2 | element 8 |
| 16 | -40.04 | d16 | air |  |
| 17 | -20.14 | 1.1 | 1.834 / 37.2 | element 9 |
| 18 | 49.06 | 5.4 | 1.48749 / 70.2 | element 10 |
| 19 | -28.35 | 0.2 | air |  |
| 20 | 93.19 | 7.68 | 1.48749 / 70.2 | element 11 |
| 21 | -25.56 | d21 | air |  |
| 22 | 176.6 | 2.87 | 1.80518 / 25.4 | element 12 |
| 23 | -105.66 | 1 | air |  |
| 24 | infinity | 28 | 1.51633 / 64.1 | glass block or cover glass |
| 25 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 3.884E-05 | -1.914E-07 | 8.984E-10 | -2.099E-12 | 1.873E-15 |
| 4 | -4.329 | 5.972E-05 | -3.24E-07 | 1.302E-09 | -3.213E-12 | 1.805E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.69 | mm | 0.0668 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 24.72 | mm | 0.0989 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
