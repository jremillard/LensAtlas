# Zoom projection lens, 12 elements, 16.72 to 27.75 mm, f/1.85 to 2.56

- lens: US7426080B2/embodiment-2
- source: US7426080B2
- example: Exemplary embodiment 2 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.72 to 27.75
- f_number: 1.85 to 2.56
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 12 elements and 2 aspheric surfaces. The focal length is 16.72 to 27.75 mm at f/1.85 to 2.56.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d8 | d11 | d13 | d16 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.72 | 2100 | 1.85 | 22.92 | 16.84 | 11 | 2.41 | 0.6 | 13.52916 |
| 2 | 27.75 | 2100 | 2.56 | 0.7 | 0.15 | 22.6 | 8.34 | 21.97 | 13.51032 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.78 | 2 | 1.76182 / 26.5 | element 1 |
| 2 | 19.58 | 6.48 | air |  |
| 3 | 50 | 3.5 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 22.22 | 13.88 | air | asphere |
| 5 | -18.9 | 1.6 | 1.48749 / 70.2 | element 3 |
| 6 | 133.27 | 3.18 | air |  |
| 7 | -328.03 | 4.98 | 1.7495 / 35.3 | element 4 |
| 8 | -33.53 | d8 | air |  |
| 9 | 79.15 | 2.72 | 1.8061 / 40.9 | element 5 |
| 10 | -731.69 | 26.8 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 33.21 | 3.28 | 1.51823 / 58.9 | element 6 |
| 13 | 139.01 | d13 | air |  |
| 14 | 84.81 | 1 | 1.834 / 37.2 | element 7 |
| 15 | 19.47 | 5.59 | 1.48749 / 70.2 | element 8 |
| 16 | -58.04 | d16 | air |  |
| 17 | -24.37 | 1.1 | 1.834 / 37.2 | element 9 |
| 18 | 41.8 | 5.08 | 1.48749 / 70.2 | element 10 |
| 19 | -36.45 | 0.15 | air |  |
| 20 | 68.16 | 7.36 | 1.48749 / 70.2 | element 11 |
| 21 | -28.08 | d21 | air |  |
| 22 | 144.44 | 2.54 | 1.80518 / 25.4 | element 12 |
| 23 | -155.62 | 2 | air |  |
| 24 | infinity | 23.61 | 1.51633 / 64.1 | glass block or cover glass |
| 25 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 3.627E-06 | -9.429E-09 | 2.756E-10 | -8.304E-13 | 1.651E-15 |
| 4 | -4.329 | 2.856E-05 | -1.581E-07 | 6.595E-10 | -1.29E-12 | 6.999E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.72 | mm | 0.0669 | printed | Exemplary embodiment 2 in text.md |
| f_2 | focal length | position 2 | 27.75 | mm | 0.111 | printed | Exemplary embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
