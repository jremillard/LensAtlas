# Fast portrait lens, 14 elements, 100 mm, f/1.45

- lens: US10942361B2/example-4
- source: US10942361B2
- example: Numerical data 4, table 4 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 100.0
- f_number: 1.45
- half_field_deg: 12.21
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

| position | focal length | F-number | half field (deg) | object distance | d5 | d18 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 1.45 | 12.21 | infinity | 30.4 | 3 | 14.5 |
| 2 | 99.26 | not given | not given | 4100 | 27.87 | 5.5 | 14.53 |
| 3 | 92.28 | not given | not given | 350 | 2.5 | 27.38 | 18.02 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.4702 | 11 | 1.59349 / 67.00 |  |
| 2 | 193.2837 | 0.5 | air |  |
| 3 | 74.855 | 12.5 | 1.43875 / 94.66 |  |
| 4 | -550.3944 | 2 | 1.65412 / 39.68 |  |
| 5 | 74.422 | d5 | air |  |
| 6 | 56.0347 | 6 | 1.89286 / 20.36 |  |
| 7 | 107.8774 | 0.5 | air |  |
| 8 | 32.3851 | 10 | 1.43875 / 94.66 |  |
| 9 | 277.832 | 2.9974 | air |  |
| 10 | 79.4323 | 2 | 1.85478 / 24.80 | asphere |
| 11 | 24.197 | 6.7447 | air |  |
| 12 | infinity | 3.5143 | air | stop |
| 13 | -60.745 | 1.5 | 1.65412 / 39.68 |  |
| 14 | 29.2377 | 8 | 1.75500 / 52.32 |  |
| 15 | -50.926 | 1.8825 | air |  |
| 16 | -30.5521 | 1.5 | 1.54814 / 45.78 |  |
| 17 | 210.4584 | 7 | 1.88300 / 40.80 |  |
| 18 | -43.07 | d18 | air |  |
| 19 | -803.3981 | 6 | 1.95375 / 32.32 |  |
| 20 | -47.2877 | 1.7 | 1.68893 / 31.07 |  |
| 21 | 77.0121 | 5.761 | air |  |
| 22 | -54.3484 | 2.3 | 1.51633 / 64.06 | asphere |
| 23 | 140.3451 | 0.5 | air |  |
| 24 | 61.7179 | 6.5 | 1.91082 / 35.25 |  |
| 25 | -261.0109 | d25 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -3.22032E-06 | 3.14236E-10 | -5.64278E-13 | 1.79148E-15 |
| 22 | 0 | -1.5876E-06 | 1.91273E-09 | 3.991E-13 | -5.06168E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Numerical data 4, table 4 in text.md |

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
