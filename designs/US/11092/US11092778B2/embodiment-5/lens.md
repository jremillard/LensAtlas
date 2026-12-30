# Fast portrait lens, 14 elements, 86.86 mm, f/1.24

- lens: US11092778B2/embodiment-5
- source: US11092778B2
- example: Numerical embodiment 5, table 5 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.86
- f_number: 1.24
- half_field_deg: 13.99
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
- Stop: surface 11.
- F-number 1.24 (focal length divided by entrance pupil diameter).
- Half field: 13.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.713 | 16.54 | 1.59349 / 67.0 |  |
| 2 | -153.487 | 0.28 | air |  |
| 3 | -148.684 | 3 | 1.65412 / 39.7 |  |
| 4 | 94.66 | 14.73 | air |  |
| 5 | 60.504 | 4.82 | 1.92286 / 20.9 |  |
| 6 | 103.55 | 0.35 | air |  |
| 7 | 38.788 | 12.08 | 1.49700 / 81.5 |  |
| 8 | 244.919 | 5.13 | air |  |
| 9 | 65.338 | 2.5 | 1.85478 / 24.8 | asphere |
| 10 | 26.734 | 10.91 | air |  |
| 11 | infinity | 4.36 | air | stop |
| 12 | -93.907 | 1.6 | 1.80518 / 25.4 |  |
| 13 | 32.496 | 10.41 | 1.88300 / 40.8 |  |
| 14 | -69.585 | 1.18 | air |  |
| 15 | -59.713 | 1.6 | 1.72047 / 34.7 |  |
| 16 | 44.503 | 1 | 1.60401 / 20.8 |  |
| 17 | 54.706 | 8.83 | 2.00100 / 29.1 |  |
| 18 | -81.26 | 2 | air |  |
| 19 | 1158.1 | 8.55 | 2.00100 / 29.1 |  |
| 20 | -39.531 | 1.8 | 1.63980 / 34.5 |  |
| 21 | 294.896 | 3.97 | air |  |
| 22 | -53.221 | 1.9 | 1.80518 / 25.4 |  |
| 23 | 86.786 | 0.15 | air |  |
| 24 | 65.251 | 4.46 | 2.00100 / 29.1 |  |
| 25 | -5158.427 | 14.46 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -2.8833E-06 | -9.024E-10 | 5.9797E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.86 | mm | 0.347 | printed | Numerical embodiment 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces have the printed values for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
