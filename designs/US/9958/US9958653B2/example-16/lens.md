# Camera lens, 13 elements, 14.43 mm, f/1.28

- lens: US9958653B2/example-16
- source: US9958653B2
- example: Example 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.28
- half_field_deg: 41.34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 13 elements and 5 aspheric surfaces. The focal length is 14.43 mm at
f/1.28, with a half field of 41.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.335 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.301 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17.105 | 4 | air |  |
| 3 | 22.655 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 13.783 | 5.65 | air | asphere |
| 5 | 47.419 | 4.91 | 2.001 / 29.14 | element 3 |
| 6 | -40.946 | 1.5 | 1.497 / 81.61 | element 4 |
| 7 | 17.739 | 6.17 | air |  |
| 8 | -18.916 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 22.938 | 5.88 | 1.72916 / 54.68 | element 6 |
| 10 | -30.236 | 1.43 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 86.514 | 5.5 | 2.001 / 29.14 | element 7 |
| 13 | -30.725 | 0.4 | air |  |
| 14 | 31.726 | 7.58 | 1.497 / 81.61 | element 8 |
| 15 | -23.755 | 1.2 | 2.001 / 29.14 | element 9 |
| 16 | -72.101 | 2.1 | air |  |
| 17 | 58.976 | 1.2 | 1.88202 / 37.22 | element 10, asphere |
| 18 | 23.004 | 7.69 | air | asphere |
| 19 | 35.206 | 1.5 | 1.85478 / 24.8 | element 11 |
| 20 | 21.523 | 7.64 | 1.6935 / 53.21 | element 12 |
| 21 | -23.391 | 2.31 | air | asphere |
| 22 | -89.135 | 1.5 | 1.85478 / 24.8 | element 13 |
| 23 | -355.544 | 10.81 | air |  |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 4.11853E-05 | -5.16604E-07 | 1.05864E-09 |
| 4 | 0 | 4.3867E-05 | -6.01995E-07 | -1.18982E-10 |
| 17 | 0 | -8.15788E-06 | 1.62936E-07 | -2.77428E-10 |
| 18 | 0 | -5.38507E-06 | 1.41312E-07 | -6.87814E-11 |
| 21 | 0 | 3.31222E-05 | -3.47713E-08 | 4.91193E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.335 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
