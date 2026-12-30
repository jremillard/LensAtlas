# Zoom projection lens, 12 elements, 16.76 to 24.75 mm, f/1.85 to 2.32

- lens: US7289281B1/embodiment-6
- source: US7289281B1
- example: Numerical embodiment 6 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.76 to 24.75
- f_number: 1.85 to 2.32
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 12 elements and 2 aspheric surfaces. The focal length is 16.76 to 24.75 mm at f/1.85 to 2.32.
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

| position | focal length | object distance | F-number | d8 | d11 | d13 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.76 | 2100 | 1.85 | 34.54 | 16.4 | 1.66 | 0.81 | 23.50162 |
| 2 | 24.75 | 2100 | 2.32 | 4.06 | 23.96 | 5.49 | 19.9 | 23.50303 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.72 | 2.2 | 1.51633 / 64.1 | element 1 |
| 2 | 22.53 | 6.34 | air |  |
| 3 | 50 | 3.5 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 24.47 | 11.62 | air | asphere |
| 5 | -29.9 | 1.6 | 1.60738 / 56.8 | element 3 |
| 6 | 55.36 | 9.37 | air |  |
| 7 | -1218.55 | 5.61 | 1.834 / 37.2 | element 4 |
| 8 | -45.56 | d8 | air |  |
| 9 | 54.47 | 3.75 | 1.71999 / 50.2 | element 5 |
| 10 | -1201.92 | 22.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 62.75 | 3.22 | 1.49699 / 81.5 | element 6 |
| 13 | -43.69 | d13 | air |  |
| 14 | -35.28 | 1 | 1.834 / 37.2 | element 7 |
| 15 | 26.53 | 5.05 | 1.48749 / 70.2 | element 8 |
| 16 | -27.43 | 2.35 | air |  |
| 17 | -19.81 | 1.1 | 1.834 / 37.2 | element 9 |
| 18 | 122.58 | 4.5 | 1.48749 / 70.2 | element 10 |
| 19 | -24.31 | 3.9 | air |  |
| 20 | 288.98 | 6.19 | 1.48749 / 70.2 | element 11 |
| 21 | -26.5 | d21 | air |  |
| 22 | 67.14 | 2.97 | 1.80518 / 25.4 | element 12 |
| 23 | -422.16 | 2 | air |  |
| 24 | infinity | 23.61 | 1.51633 / 64.1 | glass block or cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 1.474E-05 | -6.168E-08 | 3.536E-10 | -9.183E-13 | 1.132E-15 |
| 4 | -4.329 | 4.185E-05 | -1.837E-07 | 8.647E-10 | -2.541E-12 | 3.431E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.76 | mm | 0.067 | printed | Numerical embodiment 6 in text.md |
| f_2 | focal length | position 2 | 24.75 | mm | 0.099 | printed | Numerical embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
