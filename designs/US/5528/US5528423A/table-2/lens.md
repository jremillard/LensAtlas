# Zoom lens, 14 elements, 24.7 to 82.5 mm, f/3.6 to 4.6

- lens: US5528423A/table-2
- source: US5528423A
- example: Table 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 82.5
- f_number: 3.6 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Inner focusing zoom lens system". It has 14
elements and 2 aspheric surfaces. The focal length is 24.7 to 82.5 mm at f/3.6 to 4.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d14 | d21 | d27 |
|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.6 | 1.85 | 12.178 | 5.5 | 36.67359 |
| 2 | 50 | 4.3 | 18.567 | 4.755 | 1.95 | 52.14491 |
| 3 | 82.5 | 4.6 | 28.863 | 0.8 | 0.9 | 64.65385 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.961 | 2 | 1.8335 / 21 | element 1 |
| 2 | 84.034 | 5.7 | 1.618 / 63.39 | element 2 |
| 3 | -1406.193 | 0.1 | air |  |
| 4 | 43.462 | 5.3 | 1.6968 / 56.47 | element 3 |
| 5 | 100.922 | d5 | air |  |
| 6 | 100.922 | 1.33 | 1.85 / 40.04 | element 4, asphere |
| 7 | 14.217 | 5.6 | air |  |
| 8 | -44.479 | 3.1 | 1.75 / 25.14 | element 5 |
| 9 | -17.094 | 1.05 | 1.7725 / 49.77 | element 6 |
| 10 | 43.698 | 0.5 | air |  |
| 11 | 32.415 | 2.9 | 1.75 / 25.14 | element 7 |
| 12 | -92.672 | 1.9 | air |  |
| 13 | -18.201 | 1.1 | 1.7545 / 51.57 | element 8 |
| 14 | -26.737 | d14 | air |  |
| 15 | infinity | 1 | air |  |
| 16 | 33.66 | 3.6 | 1.51728 / 69.43 | element 9 |
| 17 | -60.204 | 0.12 | air |  |
| 18 | 31.125 | 5.4 | 1.5168 / 64.2 | element 10 |
| 19 | -56.466 | 2.3 | air |  |
| 20 | -25.519 | 1.3 | 1.84666 / 23.82 | element 11 |
| 21 | -160.204 | d21 | air |  |
| 22 | 47.74 | 5 | 1.5168 / 64.2 | element 12 |
| 23 | -26.191 | 4 | air |  |
| 24 | -250 | 1.6 | 1.781 / 44.55 | element 13, asphere |
| 25 | 69.649 | 2.9 | air |  |
| 26 | -27.027 | 1.9 | 1.618 / 63.39 | element 14 |
| 27 | -23.537 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.1510314E-05 | -5.0029378E-08 | 4.8420626E-10 | -2.6642103E-12 | 5.9695008E-15 |
| 24 | 0 | -3.6096279E-05 | -7.1324528E-08 | 3.7287565E-10 | -5.7986021E-12 | 2.1293063E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
