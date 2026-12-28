# Camera lens, 5 elements, 18.297 mm, f/1.6

- lens: US10095006B2/embodiment-3
- source: US10095006B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.297
- f_number: 1.6
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 18.297 mm at
f/1.6, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -2.978 | air | stop |
| 2 | 6.554371668 | 4.412 | 1.565 / 58 | element 1, asphere |
| 3 | -211.7152777 | 0.066 | air | asphere |
| 4 | 9.98718216 | 1.281 | 1.565 / 58 | element 2, asphere |
| 5 | 23.12125722 | 0.598 | air | asphere |
| 6 | 38.95570799 | 0.69 | 1.661 / 20.4 | element 3, asphere |
| 7 | 4.810621404 | 5.064 | air | asphere |
| 8 | 103.702764 | 2.166 | 1.661 / 20.4 | element 4, asphere |
| 9 | -8.013104081 | 0.264 | air | asphere |
| 10 | -5.015717295 | 0.845 | 1.565 / 58 | element 5, asphere |
| 11 | -21.11991266 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 23.89 |  |
| 13 | infinity | 2.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1348746 | -5.776488E-05 | -1.320587E-06 | -1.691E-08 | -1.152064E-09 |
| 3 | -50 | 7.217935E-05 | 2.866757E-07 | 1.310354E-07 | -2.40686E-09 |
| 4 | 3.250702 | -1.961148E-04 | -1.201508E-05 | -4.841686E-07 | 3.810963E-08 |
| 5 | 2.816764 | 1.177479E-03 | -9.835966E-05 | 2.827975E-06 | 5.896078E-08 |
| 6 | -21.39729 | -4.370928E-04 | -2.942609E-05 | 3.928295E-06 | -1.082415E-07 |
| 7 | 0.6669044 | -2.066273E-03 | 4.108396E-05 | 1.820178E-06 | -2.003579E-07 |
| 8 | 50 | -1.510328E-03 | -1.359968E-04 | 5.685535E-06 | -4.530401E-07 |
| 9 | 0.0568708 | -1.898175E-04 | -1.393332E-04 | -6.751E-07 | 9.779517E-08 |
| 10 | -2.49489 | -5.518352E-04 | -6.669906E-05 | -4.023061E-06 | 1.984131E-07 |
| 11 | 4.940616 | -9.989111E-04 | -9.25776E-07 | -1.037336E-06 | -3.567327E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.2969 | mm | 0.0732 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.3 | mm | 0.0904 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 29.963 | mm | 0.24 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.298 | mm | 0.0664 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.243 | mm | 0.0899 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.83 | mm | 0.0946 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated -8.37046), `f_element4` (calculated 11.3407): printed
  focal lengths are computed at the 555 nm reference wavelength; the table's low-Abbe index is a
  d-line value.
