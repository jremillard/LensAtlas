# Zoom projection lens, 12 elements, 16.74 to 27.83 mm, f/1.85 to 2.77

- lens: US7289281B1/embodiment-4
- source: US7289281B1
- example: Numerical embodiment 4 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.74 to 27.83
- f_number: 1.85 to 2.77
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 12 elements and 2 aspheric surfaces. The focal length is 16.74 to 27.83 mm at f/1.85 to 2.77.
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

| position | focal length | object distance | F-number | d6 | d8 | d11 | d13 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.74 | 2100 | 1.85 | 10.1 | 21.36 | 11.65 | 6.91 | 0.94 | 23.53737 |
| 2 | 27.83 | 2100 | 2.77 | 5.8 | 0.7 | 0.15 | 25.7 | 18.61 | 23.53161 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.61 | 2.2 | 1.76182 / 26.5 | element 1 |
| 2 | 21.69 | 6.1 | air |  |
| 3 | 50 | 3.5 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 24.36 | 12.58 | air | asphere |
| 5 | -25.13 | 1.6 | 1.48749 / 70.2 | element 3 |
| 6 | 72.6 | d6 | air |  |
| 7 | -298.89 | 5.11 | 1.7495 / 35.3 | element 4 |
| 8 | -44.66 | d8 | air |  |
| 9 | 60.75 | 3.47 | 1.8061 / 40.9 | element 5 |
| 10 | 2621.93 | 29.05 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 43.15 | 3.4 | 1.49699 / 81.5 | element 6 |
| 13 | -124.34 | d13 | air |  |
| 14 | -98.26 | 1 | 1.834 / 37.2 | element 7 |
| 15 | 16.52 | 5.79 | 1.48749 / 70.2 | element 8 |
| 16 | -28.65 | 3.13 | air |  |
| 17 | -14.58 | 1.1 | 1.834 / 37.2 | element 9 |
| 18 | 601.35 | 5.51 | 1.48749 / 70.2 | element 10 |
| 19 | -18.1 | 0.15 | air |  |
| 20 | 183.89 | 7.63 | 1.48749 / 70.2 | element 11 |
| 21 | -23.05 | d21 | air |  |
| 22 | 1068.17 | 2.73 | 1.80518 / 25.4 | element 12 |
| 23 | -71.85 | 2 | air |  |
| 24 | infinity | 23.61 | 1.51633 / 64.1 | glass block or cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 7.403E-06 | 4.648E-09 | 1.287E-10 | -5.312E-13 | 1.045E-15 |
| 4 | -4.329 | 3.14E-05 | -8.824E-08 | 4.914E-10 | -1.821E-12 | 3.347E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.74 | mm | 0.067 | printed | Numerical embodiment 4 in text.md |
| f_2 | focal length | position 2 | 27.83 | mm | 0.111 | printed | Numerical embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
