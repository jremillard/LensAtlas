# Fast portrait lens, 14 elements, 86.5 mm, f/1.24

- lens: US10942361B2/example-2
- source: US10942361B2
- example: Numerical data 2, table 2 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 86.5
- f_number: 1.24
- half_field_deg: 14.05
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens by Canon with a medium long focal length for a full-frame camera. The second member with
the stop moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d18 |
|---|---|---|---|---|---|---|
| 1 | 86.5 | 1.24 | 14.05 | infinity | 16.27 | 2 |
| 2 | 86.37 | not given | not given | 4000 | 13.88 | 4.39 |
| 3 | 85.82 | not given | not given | 700 | 2.5 | 15.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.4639 | 9 | 1.75500 / 52.32 |  |
| 2 | 151.8003 | 0.5 | air |  |
| 3 | 61.8854 | 11 | 1.43875 / 94.66 |  |
| 4 | 800 | 2 | 1.61340 / 44.27 |  |
| 5 | 42.498 | d5 | air |  |
| 6 | 52.6458 | 5.5 | 1.80809 / 22.76 |  |
| 7 | 88.0595 | 0.5 | air |  |
| 8 | 33.5 | 11.8 | 1.49700 / 81.54 |  |
| 9 | 347.7223 | 1.2 | air |  |
| 10 | 73.9307 | 2 | 1.85478 / 24.80 | asphere |
| 11 | 25.9345 | 8.7 | air |  |
| 12 | infinity | 4.5 | air | stop |
| 13 | -57.3706 | 1.6 | 1.72047 / 34.71 |  |
| 14 | 127.0378 | 8 | 1.90043 / 37.37 |  |
| 15 | -54.2677 | 1.7176 | air |  |
| 16 | -37.6961 | 1.5 | 1.60342 / 38.03 |  |
| 17 | 54.816 | 9 | 1.88300 / 40.80 |  |
| 18 | -55.6956 | d18 | air |  |
| 19 | 94.3506 | 10 | 1.88300 / 40.80 |  |
| 20 | -49.1069 | 1.7 | 1.64769 / 33.79 |  |
| 21 | 45.7002 | 7.7933 | air |  |
| 22 | -68.8229 | 2.3 | 1.68893 / 31.07 | asphere |
| 23 | infinity | 0.5 | air | asphere |
| 24 | 64.7739 | 5.3 | 1.85478 / 24.80 |  |
| 25 | 502.6807 | 13.917 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -2.34369E-06 | -4.57974E-10 | 3.89088E-13 | -2.38394E-16 |
| 22 | 0 | -1.35723E-05 | 2.80731E-08 | -4.82515E-11 | 4.46053E-14 |
| 23 | 0 | -1.1349E-05 | 2.66457E-08 | -4.04256E-11 | 3.66763E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 86.5 | mm | 0.346 | printed | Numerical data 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not mark the stop. Surface 12, the only plane surface between the two halves of
  the second member, is taken as the stop.
- The patent does not print the field. The half field is calculated from the focal length and the
  full-frame image height of 21.64 mm.
- The object distances are measured from surface 1: with them the image stays at the same place.
- The focal lengths for the near objects are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
