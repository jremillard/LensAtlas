# Zoom projection lens, 10 elements, 16.72 to 21.42 mm, f/1.95 to 2.27

- lens: US7433130B2/embodiment-6
- source: US7433130B2
- example: Numerical Embodiment 6 in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.72 to 21.42
- f_number: 1.95 to 2.27
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 10 elements and 2 aspheric surfaces. The focal length is 16.72 to 21.42 mm at f/1.95 to 2.27.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d4 | d6 | d9 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.72 | 2100 | 1.95 | 19.72 | 44.21 | 10.61 | 0.6 | 12.8272 |
| 2 | 21.42 | 2100 | 2.27 | 17.22 | 27.03 | 16.59 | 14.29 | 12.83669 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.11 | 3 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 20.35 | 11.79 | air | asphere |
| 3 | -45.67 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 50.11 | d4 | air |  |
| 5 | -242.74 | 4.72 | 1.8061 / 40.9 | element 3 |
| 6 | -50.01 | d6 | air |  |
| 7 | 40.66 | 4.34 | 1.60738 / 56.8 | element 4 |
| 8 | -311.47 | 15.76 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -196.78 | 1 | 1.834 / 37.2 | element 5 |
| 11 | 21.89 | 4.94 | 1.48749 / 70.2 | element 6 |
| 12 | -27.53 | 2.64 | air |  |
| 13 | -16.65 | 1.2 | 1.834 / 37.2 | element 7 |
| 14 | 49.19 | 5.2 | 1.48749 / 70.2 | element 8 |
| 15 | -25.49 | 2.19 | air |  |
| 16 | 266.17 | 7.69 | 1.48749 / 70.2 | element 9 |
| 17 | -22.85 | d17 | air |  |
| 18 | 66.65 | 3.49 | 1.7495 / 35.3 | element 10 |
| 19 | -162.33 | 2 | air |  |
| 20 | infinity | 23.61 | 1.51633 / 64.1 | glass block or cover glass |
| 21 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.117E-05 | -1.127E-07 | 3.619E-10 | -6.12E-13 | 4.159E-16 |
| 2 | 0 | 1.982E-05 | -1.527E-07 | 3.935E-10 | -3.409E-13 | -7.9E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.72 | mm | 0.0669 | printed | Numerical Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 21.42 | mm | 0.0857 | printed | Numerical Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
