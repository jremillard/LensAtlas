# Zoom projection lens, 12 elements, 16.69 to 24.72 mm, f/1.95 to 2.53

- lens: US7545578B2/example-1
- source: US7545578B2
- example: Numerical Example 1 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.69 to 24.72
- f_number: 1.95 to 2.53
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 12 elements and 2 aspheric surfaces. The focal length is 16.69 to 24.72 mm at f/1.95 to 2.53.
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
| 1 | 16.69 | 2100 | 1.95 | 16.67 | 40.83 | 11.89 | 2.57 | 5.14 | 10.16779 |
| 2 | 24.72 | 2100 | 2.53 | 0.7 | 27.04 | 21.39 | 5.41 | 22.56 | 10.17627 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.99 | 1.9 | 1.7495 / 35.3 | element 1 |
| 2 | 18.24 | 6.2 | air |  |
| 3 | 60 | 2.8 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 26.53 | 9.66 | air | asphere |
| 5 | -25.23 | 1.5 | 1.60311 / 60.6 | element 3 |
| 6 | 104.21 | 4.5 | air |  |
| 7 | 527.21 | 6.53 | 1.60342 / 38 | element 4 |
| 8 | -33.28 | d8 | air |  |
| 9 | 79.82 | 3.59 | 1.66998 / 39.3 | element 5 |
| 10 | -210.12 | d10 | air |  |
| 11 | 36.53 | 3.8 | 1.5168 / 64.2 | element 6 |
| 12 | 7504.65 | 4.23 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 309.8 | 1 | 1.834 / 37.2 | element 7 |
| 15 | 19.13 | 5.28 | 1.48749 / 70.2 | element 8 |
| 16 | -38.25 | d16 | air |  |
| 17 | -19.33 | 1.1 | 1.834 / 37.2 | element 9 |
| 18 | 47.26 | 5.38 | 1.48749 / 70.2 | element 10 |
| 19 | -27.62 | 0.5 | air |  |
| 20 | 97.46 | 7.17 | 1.48749 / 70.2 | element 11 |
| 21 | -24.53 | d21 | air |  |
| 22 | 186.01 | 2.76 | 1.80518 / 25.4 | element 12 |
| 23 | -100.56 | 1 | air |  |
| 24 | infinity | 28 | 1.51633 / 64.1 | glass block or cover glass |
| 25 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 3.926E-05 | -1.694E-07 | 6.613E-10 | -1.07E-12 | 2.387E-16 |
| 4 | -4.329 | 5.292E-05 | -2.753E-07 | 8.831E-10 | -1.443E-12 | -1.109E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.69 | mm | 0.0668 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 24.72 | mm | 0.0989 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
