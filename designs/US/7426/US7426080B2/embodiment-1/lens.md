# Zoom projection lens, 14 elements, 19.42 to 32.05 mm, f/1.75 to 2.64

- lens: US7426080B2/embodiment-1
- source: US7426080B2
- example: Exemplary embodiment 1 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 19.42 to 32.05
- f_number: 1.75 to 2.64
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 14 elements and 4 aspheric surfaces. The focal length is 19.42 to 32.05 mm at f/1.75 to 2.64.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d8 | d11 | d14 | d16 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 19.42 | 1760 | 1.75 | 25.07 | 0.7 | 24.22 | 2.87 | 0.6 | 11.80834 |
| 2 | 32.05 | 1760 | 2.64 | 1.33 | 0.7 | 0.67 | 25.53 | 25.23 | 11.81621 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.03 | 2.8 | 1.51633 / 64.1 | element 1 |
| 2 | 26.57 | 7.6 | air |  |
| 3 | 116.21 | 4 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 28.4 | 15.47 | air | asphere |
| 5 | -28.59 | 2 | 1.61272 / 58.7 | element 3 |
| 6 | 210.52 | 1.31 | air |  |
| 7 | -706.97 | 4.99 | 1.834 / 37.2 | element 4 |
| 8 | -49.69 | d8 | air |  |
| 9 | 283.64 | 8.03 | 1.7495 / 35.3 | element 5 |
| 10 | -35.36 | 2 | 1.80518 / 25.4 | element 6 |
| 11 | -137.29 | d11 | air |  |
| 12 | 44.41 | 5.09 | 1.6968 / 55.5 | element 7 |
| 13 | 680.82 | 10 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 53.89 | 2.32 | 1.48749 / 70.2 | element 8 |
| 16 | 250.69 | d16 | air |  |
| 17 | -41.36 | 2.78 | 1.60311 / 60.6 | element 9 |
| 18 | -19.12 | 1.2 | 1.834 / 37.2 | element 10 |
| 19 | 25.82 | 5.04 | 1.48749 / 70.2 | element 11 |
| 20 | -60.72 | 3.88 | air |  |
| 21 | -209.2 | 3.5 | 1.52996 / 55.8 | element 12, asphere |
| 22 | -128.51 | 0.5 | air | asphere |
| 23 | 230.9 | 7.57 | 1.60311 / 60.6 | element 13 |
| 24 | -31.72 | d24 | air |  |
| 25 | 116.77 | 4.46 | 1.61272 / 58.7 | element 14 |
| 26 | -105.28 | 2 | air |  |
| 27 | infinity | 31.34 | 1.51633 / 64.1 | glass block or cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.567E-05 | -3.486E-08 | 1.005E-10 | -1.441E-13 | 1.235E-16 |
| 4 | 0 | 8.84E-06 | -5.126E-08 | 1.695E-10 | -3.432E-13 | 4.314E-16 |
| 21 | 0 | -1.434E-05 | -4.971E-08 | 5.175E-10 | -2.528E-12 | 5.126E-15 |
| 22 | 0 | -8.967E-06 | -3.292E-08 | 2.392E-10 | -9.261E-13 | 1.463E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.42 | mm | 0.0777 | printed | Exemplary embodiment 1 in text.md |
| f_2 | focal length | position 2 | 32.05 | mm | 0.128 | printed | Exemplary embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- Thickness d16 at the long end: the patent prints 25.22, used is 25.53. The sum of the moving
  spaces is then the same at both ends (53.46), and the printed focal length and the image place
  come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
