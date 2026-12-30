# Fast portrait lens, 13 elements, 86.29 mm, f/1.24

- lens: US11092778B2/embodiment-6
- source: US11092778B2
- example: Numerical embodiment 6, table 6 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.29
- f_number: 1.24
- half_field_deg: 14.08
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
- F-number 1.24 (focal length divided by entrance pupil diameter).
- Half field: 14.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.505 | 16.34 | 1.59349 / 67.0 |  |
| 2 | -207.421 | 3 | 1.65412 / 39.7 |  |
| 3 | 88.31 | 12.79 | air |  |
| 4 | 53.957 | 5.13 | 1.92286 / 20.9 |  |
| 5 | 90.164 | 0.15 | air |  |
| 6 | 37.089 | 10.81 | 1.49700 / 81.5 |  |
| 7 | 138.376 | 2.9 | air |  |
| 8 | 55.191 | 2.5 | 1.85478 / 24.8 | asphere |
| 9 | 25.251 | 14.24 | air |  |
| 10 | infinity | 5.2 | air | stop |
| 11 | -57.334 | 1.6 | 1.85478 / 24.8 |  |
| 12 | 32.39 | 11.51 | 1.88300 / 40.8 |  |
| 13 | -44.678 | 1.69 | air |  |
| 14 | -36.154 | 1.6 | 1.59551 / 39.2 |  |
| 15 | 57.737 | 1 | 1.60401 / 20.8 |  |
| 16 | 72.799 | 8.84 | 2.00100 / 29.1 |  |
| 17 | -95.211 | 1 | air |  |
| 18 | 174.149 | 9.63 | 2.00100 / 29.1 |  |
| 19 | -51.87 | 1.8 | 1.68893 / 31.1 |  |
| 20 | 45.435 | 0.5 | air |  |
| 21 | 41.529 | 4.75 | 1.85135 / 40.1 |  |
| 22 | 68.796 | 20 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.0271E-06 | -6.9347E-10 | 3.1021E-13 |
| 22 | 0 | 1.306E-06 | 3.1589E-10 | 1.5276E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.29 | mm | 0.345 | printed | Numerical embodiment 6, table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces have the printed values for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
