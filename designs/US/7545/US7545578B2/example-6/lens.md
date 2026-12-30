# Zoom projection lens, 13 elements, 16.74 to 24.73 mm, f/1.95 to 2.55

- lens: US7545578B2/example-6
- source: US7545578B2
- example: Numerical Example 6 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.74 to 24.73
- f_number: 1.95 to 2.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 13 elements and 2 aspheric surfaces. The focal length is 16.74 to 24.73 mm at f/1.95 to 2.55.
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

| position | focal length | object distance | F-number | d8 | d10 | d13 | d18 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.74 | 2100 | 1.95 | 15.42 | 38.17 | 7.83 | 3.4 | 2.67 | 10.13541 |
| 2 | 24.73 | 2100 | 2.55 | 0.7 | 22.75 | 17.42 | 5.63 | 20.99 | 10.12873 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.71 | 1.9 | 1.7495 / 35.3 | element 1 |
| 2 | 18.74 | 5.94 | air |  |
| 3 | 60 | 2.8 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 25.88 | 10.46 | air | asphere |
| 5 | -24.46 | 1.5 | 1.60311 / 60.6 | element 3 |
| 6 | 135.39 | 4.73 | air |  |
| 7 | -21784.11 | 6.42 | 1.60342 / 38 | element 4 |
| 8 | -33.5 | d8 | air |  |
| 9 | 88.2 | 3.71 | 1.66998 / 39.3 | element 5 |
| 10 | -173.86 | d10 | air |  |
| 11 | 36.32 | 4.28 | 1.5168 / 64.2 | element 6 |
| 12 | -4185.69 | 9.91 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -296.11 | 1 | 1.834 / 37.2 | element 7 |
| 15 | 19.95 | 5.16 | 1.48749 / 70.2 | element 8 |
| 16 | -35.68 | 0.49 | air |  |
| 17 | 193.01 | 1.79 | 1.497 / 81.5 | element 9 |
| 18 | -660.9 | d18 | air |  |
| 19 | -19.09 | 1.1 | 1.834 / 37.2 | element 10 |
| 20 | 45.97 | 5.27 | 1.48749 / 70.2 | element 11 |
| 21 | -27.41 | 0.5 | air |  |
| 22 | 110.17 | 7.71 | 1.48749 / 70.2 | element 12 |
| 23 | -23.56 | d23 | air |  |
| 24 | 156.03 | 2.83 | 1.80518 / 25.4 | element 13 |
| 25 | -106.43 | 1 | air |  |
| 26 | infinity | 28 | 1.5168 / 64.2 | glass block or cover glass |
| 27 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 4.385E-05 | -1.719E-07 | 6.818E-10 | -1.21E-12 | 9.533E-16 |
| 4 | -4.329 | 6.189E-05 | -2.726E-07 | 8.542E-10 | -1.188E-12 | -8.527E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.74 | mm | 0.067 | printed | Numerical Example 6 in text.md |
| f_2 | focal length | position 2 | 24.73 | mm | 0.0989 | printed | Numerical Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
