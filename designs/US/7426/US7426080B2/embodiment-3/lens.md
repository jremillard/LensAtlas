# Zoom projection lens, 14 elements, 19.42 to 27.18 mm, f/1.75 to 2.65

- lens: US7426080B2/embodiment-3
- source: US7426080B2
- example: Exemplary embodiment 3 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 19.42 to 27.18
- f_number: 1.75 to 2.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 14 elements and 4 aspheric surfaces. The focal length is 19.42 to 27.18 mm at f/1.75 to 2.65.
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

| position | focal length | object distance | F-number | d8 | d14 | d16 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 19.42 | 1760 | 1.75 | 17.9 | 25.01 | 2.99 | 0.6 | 11.79569 |
| 2 | 27.18 | 1760 | 2.65 | 2.21 | 9.43 | 19.36 | 15.5 | 11.79856 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.28 | 2.8 | 1.60311 / 60.6 | element 1 |
| 2 | 26.32 | 6.86 | air |  |
| 3 | 85.88 | 4 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 26 | 15.17 | air | asphere |
| 5 | -31.67 | 2 | 1.60311 / 60.6 | element 3 |
| 6 | 95.56 | 1.47 | air |  |
| 7 | 302.88 | 4.91 | 1.834 / 37.2 | element 4 |
| 8 | -65.49 | d8 | air |  |
| 9 | -511.25 | 2 | 1.80518 / 25.4 | element 5 |
| 10 | 41.91 | 8.86 | 1.7495 / 35.3 | element 6 |
| 11 | -94.53 | 0.15 | air |  |
| 12 | 41.62 | 5.53 | 1.7725 / 49.6 | element 7 |
| 13 | 553.88 | 10 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 65.36 | 1.96 | 1.48749 / 70.2 | element 8 |
| 16 | -11844.44 | d16 | air |  |
| 17 | -30.32 | 2.84 | 1.60311 / 60.6 | element 9 |
| 18 | -16.87 | 1.2 | 1.834 / 37.2 | element 10 |
| 19 | 31.24 | 5.49 | 1.48749 / 70.2 | element 11 |
| 20 | -38.72 | 2.78 | air |  |
| 21 | -80.94 | 3.5 | 1.52996 / 55.8 | element 12, asphere |
| 22 | -68 | 0.5 | air | asphere |
| 23 | 329.52 | 7.96 | 1.60311 / 60.6 | element 13 |
| 24 | -29.63 | d24 | air |  |
| 25 | 81.12 | 5.05 | 1.48749 / 70.2 | element 14 |
| 26 | -112.06 | 2 | air |  |
| 27 | infinity | 31.34 | 1.51633 / 64.1 | glass block or cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.641E-05 | -3.528E-08 | 1.022E-10 | -1.518E-13 | 1.294E-16 |
| 4 | 0 | 1.01E-05 | -4.988E-08 | 1.667E-10 | -3.81E-13 | 5.116E-16 |
| 21 | 0 | -1.678E-05 | -5.448E-08 | 5.14E-10 | -2.627E-12 | 5.195E-15 |
| 22 | 0 | -9.868E-06 | -2.984E-08 | 2.018E-10 | -7.819E-13 | 1.176E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.42 | mm | 0.0777 | printed | Exemplary embodiment 3 in text.md |
| f_2 | focal length | position 2 | 27.18 | mm | 0.109 | printed | Exemplary embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
