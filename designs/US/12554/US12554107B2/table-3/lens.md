# Wide-angle lens, 7 elements, 2.88 mm, f/1.86

- lens: US12554107B2/table-3
- source: US12554107B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 1.86
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Ultra wide angle lens
and imaging device". It has 7 elements and 2 aspheric surfaces. The focal length is 2.88 mm at
f/1.86, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.208 | 1 | 1.8348 / 42.73 | element 1 |
| 2 | 4.564 | 4.996 | air |  |
| 3 | -10.135 | 0.672 | 1.5923 / 68.53 | element 2 |
| 4 | 5.175 | 1.035 | air |  |
| 5 | 15.923 | 2.9 | 1.9537 / 32.32 | element 3 |
| 6 | -15.923 | 1.819 | air |  |
| 7 | 13.503 | 2.167 | 1.697 / 55.53 | element 4 |
| 8 | -8.47 | -0.055 | air |  |
| 9 | infinity | 0.311 | air | stop in the patent, stop |
| 10 | 14.391 | 3.112 | 1.593 / 68.53 | 9 in the patent, element 5 |
| 11 | -3.604 | 1.333 | 1.7612 / 26.61 | 10 in the patent, element 6 |
| 12 | 8.599 | 1.144 | air | 11 in the patent |
| 13 | 9.826 | 2.614 | 1.613 / 60.61 | 12 in the patent, element 7, asphere |
| 14 | -6.251 | 0.15 | air | 13 in the patent, asphere |
| 15 | infinity | 0.4 | 1.517 / 64.21 | 14 in the patent |
| 16 | infinity | 3.766 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | -3.876 | -6.58E-04 | 8.8E-05 | -6.025E-06 | 5.725E-07 | -1.155E-08 |
| 14 | -0.786 | 3.807E-04 | -4.523E-05 | 1.425E-05 | -1.292E-06 | 5.492E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
