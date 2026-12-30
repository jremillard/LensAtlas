# Fast portrait lens, 14 elements, 86.53 mm, f/1.24

- lens: US11092778B2/embodiment-1
- source: US11092778B2
- example: Numerical embodiment 1, table 1 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.53
- f_number: 1.24
- half_field_deg: 14.04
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
- Half field: 14.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.655 | 15.57 | 1.61800 / 63.4 |  |
| 2 | -149.456 | 3 | 1.72047 / 34.7 |  |
| 3 | 112.469 | 14.36 | air |  |
| 4 | 67.332 | 5.75 | 1.92286 / 20.9 |  |
| 5 | 141.236 | 0.3 | air |  |
| 6 | 39.868 | 11.43 | 1.49700 / 81.5 |  |
| 7 | 200.86 | 6.51 | air |  |
| 8 | 75.484 | 2.5 | 1.85478 / 24.8 | asphere |
| 9 | 27.701 | 10.68 | air |  |
| 10 | infinity | 4.51 | air | stop |
| 11 | -85.831 | 1.5 | 1.85478 / 24.8 |  |
| 12 | 33.313 | 9.5 | 1.88300 / 40.8 |  |
| 13 | -68.563 | 2.28 | air |  |
| 14 | -48.43 | 1.7 | 1.54072 / 47.2 |  |
| 15 | 58.169 | 1 | 1.60401 / 20.8 |  |
| 16 | 77.751 | 6.95 | 1.95375 / 32.3 |  |
| 17 | -77.751 | 1.64 | air |  |
| 18 | 204.839 | 7 | 1.95375 / 32.3 |  |
| 19 | -48.06 | 2.2 | 1.62004 / 36.3 |  |
| 20 | 97.164 | 5.4 | air |  |
| 21 | -52.101 | 1.65 | 1.68893 / 31.1 |  |
| 22 | 237.864 | 0.15 | air |  |
| 23 | 97.826 | 4 | 1.90043 / 37.4 |  |
| 24 | -370.202 | 14.91 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.2875E-06 | -2.1286E-10 | 2.6709E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.53 | mm | 0.346 | printed | Numerical embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces have the printed values for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
