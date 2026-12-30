# Fast portrait lens, 14 elements, 131 mm, f/1.41

- lens: US11092778B2/embodiment-4
- source: US11092778B2
- example: Numerical embodiment 4, table 4 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 131.0
- f_number: 1.41
- half_field_deg: 9.38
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
- Stop: surface 10.
- F-number 1.41 (focal length divided by entrance pupil diameter).
- Half field: 9.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.747 | 19.45 | 1.59282 / 68.6 |  |
| 2 | -266.533 | 3.8 | 1.80610 / 33.3 |  |
| 3 | 279.509 | 28.9 | air |  |
| 4 | 89.897 | 6.34 | 1.89286 / 20.4 |  |
| 5 | 198.679 | 0.15 | air |  |
| 6 | 49.365 | 13.93 | 1.49700 / 81.5 |  |
| 7 | 233.752 | 7.96 | air |  |
| 8 | 132.469 | 3 | 1.85478 / 24.8 | asphere |
| 9 | 34.502 | 24.74 | air |  |
| 10 | infinity | 2.6 | air | stop |
| 11 | 374.702 | 2 | 1.72825 / 28.5 |  |
| 12 | 30.787 | 10.05 | 1.72916 / 54.7 |  |
| 13 | -103.672 | 1.51 | air |  |
| 14 | -74.493 | 2 | 1.72047 / 34.7 |  |
| 15 | 34.769 | 7.66 | 1.76182 / 26.5 |  |
| 16 | -154.919 | 2.43 | air |  |
| 17 | -95.585 | 3.5 | 1.80810 / 22.8 |  |
| 18 | -63.407 | 5.39 | air |  |
| 19 | -623.111 | 4.93 | 1.88300 / 40.8 |  |
| 20 | -50.035 | 2.3 | 1.48749 / 70.2 |  |
| 21 | 164.745 | 6.85 | air |  |
| 22 | -50.699 | 2.5 | 1.72825 / 28.5 |  |
| 23 | 49.073 | 6.43 | 2.00100 / 29.1 |  |
| 24 | -315.413 | 13.87 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -7.4725E-07 | 1.0692E-10 | -2.8576E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 131 | mm | 0.524 | printed | Numerical embodiment 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces have the printed values for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
