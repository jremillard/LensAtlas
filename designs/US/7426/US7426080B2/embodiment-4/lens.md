# Zoom projection lens, 12 elements, 16.76 to 24.74 mm, f/1.85 to 2.32

- lens: US7426080B2/embodiment-4
- source: US7426080B2
- example: Exemplary embodiment 4 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.76 to 24.74
- f_number: 1.85 to 2.32
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 12 elements and 2 aspheric surfaces. The focal length is 16.76 to 24.74 mm at f/1.85 to 2.32.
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

| position | focal length | object distance | F-number | d8 | d11 | d13 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.76 | 2100 | 1.85 | 34.91 | 16.29 | 1.68 | 1.12 | 13.50874 |
| 2 | 24.74 | 2100 | 2.32 | 4.45 | 23.67 | 5.33 | 20.56 | 13.49414 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.63 | 2.2 | 1.51633 / 64.1 | element 1 |
| 2 | 22.48 | 6.32 | air |  |
| 3 | 50 | 3.5 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 24.28 | 11.66 | air | asphere |
| 5 | -29.44 | 1.6 | 1.60738 / 56.8 | element 3 |
| 6 | 54.58 | 8.97 | air |  |
| 7 | -2051.09 | 5.69 | 1.834 / 37.2 | element 4 |
| 8 | -44.89 | d8 | air |  |
| 9 | 54.01 | 3.69 | 1.72 / 50.2 | element 5 |
| 10 | -1708.06 | 21.79 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 61.33 | 3.29 | 1.48749 / 70.2 | element 6 |
| 13 | -43.03 | d13 | air |  |
| 14 | -34.47 | 1 | 1.834 / 37.2 | element 7 |
| 15 | 26.44 | 5.27 | 1.48749 / 70.2 | element 8 |
| 16 | -25.66 | 2.47 | air |  |
| 17 | -19.93 | 1.1 | 1.834 / 37.2 | element 9 |
| 18 | 116.35 | 4.47 | 1.48749 / 70.2 | element 10 |
| 19 | -25.09 | 3.79 | air |  |
| 20 | 273.67 | 6.24 | 1.48749 / 70.2 | element 11 |
| 21 | -26.29 | d21 | air |  |
| 22 | 64.01 | 2.95 | 1.80518 / 25.4 | element 12 |
| 23 | -725.84 | 2 | air |  |
| 24 | infinity | 23.61 | 1.51633 / 64.1 | glass block or cover glass |
| 25 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 1.511E-05 | -6.228E-08 | 3.545E-10 | -9.188E-13 | 1.142E-15 |
| 4 | -4.329 | 4.279E-05 | -1.871E-07 | 8.66E-10 | -2.519E-12 | 3.378E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.76 | mm | 0.067 | printed | Exemplary embodiment 4 in text.md |
| f_2 | focal length | position 2 | 24.74 | mm | 0.099 | printed | Exemplary embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
