# Camera lens, 9 elements, 4.84 mm, f/3.41

- lens: US9335527B2/embodiment-5
- source: US9335527B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: 3.41
- half_field_deg: 40.54
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and electronic apparatus
including the same". It has 9 elements and 7 aspheric surfaces. The focal length is 4.84 mm at
f/3.41, with a half field of 40.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5415 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.7061 | 0.5 | 1.92286 / 20.88 | element 1 |
| 2 | 13.851 | 2.47 | 1.61738 / 63.71 | element 2 |
| 3 | -100.6428 | 0.535 | air | asphere |
| 4 | -43.7744 | 0.3948 | 1.8061 / 40.73 | element 3 |
| 5 | 5.9833 | 1.9676 | air |  |
| 6 | -310.7674 | 0.5962 | 1.5147 / 63.78 | element 4, asphere |
| 7 | 8.1389 | 0.1601 | air | asphere |
| 8 | 8.3673 | 1.258 | 2.1042 / 17.02 | element 5 |
| 9 | 14.587 | 11.521 | air |  |
| 10 | 4.4267 | 1.4628 | 1.589 / 61.05 | element 6, asphere |
| 11 | -13.0662 | 0.1 | air | asphere |
| 12 | 5.1827 | 0.9174 | 1.6258 / 35.74 | element 7 |
| 13 | 30.3011 | 0.35 | 1.805 / 25.45 | element 8 |
| 14 | 3.1673 | 4.498 | air |  |
| 15 | 32.3776 | 1.6189 | 1.5312 / 56.51 | element 9, asphere |
| 16 | -13.5041 | 3.781 | air | asphere |
| 17 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.273 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.418705E-05 | 2.127073E-08 | -4.671336E-10 | 0 |
| 6 | -10 | -2.397155E-03 | 1.280435E-04 | -2.730769E-06 | 5.390368E-08 |
| 7 | 0.186565 | -2.681391E-03 | 1.575167E-04 | -3.859581E-06 | 7.495292E-08 |
| 10 | -0.605858 | -3.401302E-04 | -9.57419E-06 | 1.353175E-05 | -1.273953E-06 |
| 11 | -9.946736 | 2.413661E-04 | 1.190952E-05 | 1.200669E-05 | -1.276523E-06 |
| 15 | -0.879655 | 1.316549E-03 | -1.37929E-04 | 8.068762E-06 | -1.692232E-07 |
| 16 | -2.854375 | 1.961353E-03 | -2.101189E-04 | 1.128515E-05 | -2.25441E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.0194 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
