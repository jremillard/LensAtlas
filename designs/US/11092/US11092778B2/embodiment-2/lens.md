# Fast portrait lens, 15 elements, 71.5 mm, f/1.24

- lens: US11092778B2/embodiment-2
- source: US11092778B2
- example: Numerical embodiment 2, table 2 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.5
- f_number: 1.24
- half_field_deg: 16.84
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens by Canon for portraits with a full-frame camera. A lens member in the middle, with
the stop, moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number 1.24 (focal length divided by entrance pupil diameter).
- Half field: 16.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1138.145 | 4 | 1.49700 / 81.5 |  |
| 2 | -214.828 | 2.02 | air |  |
| 3 | -127.51 | 3 | 1.54814 / 45.8 |  |
| 4 | 55.168 | 0.36 | air |  |
| 5 | 56.148 | 13.46 | 1.59349 / 67.0 |  |
| 6 | -272.562 | 10.95 | air |  |
| 7 | 65.476 | 3.61 | 1.89286 / 20.4 |  |
| 8 | 101.465 | 0.15 | air |  |
| 9 | 40.646 | 12.72 | 1.49700 / 81.5 |  |
| 10 | 425.82 | 10.53 | air |  |
| 11 | 67.059 | 2.5 | 1.85478 / 24.8 | asphere |
| 12 | 29.596 | 9.56 | air |  |
| 13 | infinity | 4.31 | air | stop |
| 14 | -99.074 | 1.5 | 1.69895 / 30.1 |  |
| 15 | 30.811 | 8.02 | 1.80400 / 46.6 |  |
| 16 | -79.612 | 1.8 | air |  |
| 17 | -51.867 | 1.7 | 1.71736 / 29.5 |  |
| 18 | 40.919 | 1.5 | 1.60401 / 20.8 |  |
| 19 | 59.136 | 6.79 | 1.95375 / 32.3 |  |
| 20 | -59.136 | 3.02 | air |  |
| 21 | 95.42 | 6.88 | 1.88300 / 40.8 |  |
| 22 | -51.595 | 2.2 | 1.56732 / 42.8 |  |
| 23 | 58.097 | 7.4 | air |  |
| 24 | -42.217 | 1.65 | 1.58144 / 40.8 |  |
| 25 | -2529.799 | 0.15 | air |  |
| 26 | 105.125 | 3 | 2.00100 / 29.1 |  |
| 27 | 696.276 | 13.49 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -3.5252E-06 | -1.7616E-09 | 6.4515E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.5 | mm | 0.286 | printed | Numerical embodiment 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces have the printed values for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
