# Camera lens, 14 elements, 17.27 mm, f/1.28

- lens: US10191253B2/example-3
- source: US10191253B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.27
- f_number: 1.28
- half_field_deg: 36.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPRATION from the patent "Single focus optical system and optical
apparatus using the same". It has 14 elements and 3 aspheric surfaces. The focal length is 17.27 mm
at f/1.28, with a half field of 36.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 15.94 | 6.68 | air |  |
| 3 | 117.273 | 1.2 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 43.893 | 5.24 | 2.00069 / 25.46 | element 3 |
| 5 | -32.953 | 1.2 | 1.58144 / 40.75 | element 4 |
| 6 | 17.981 | 6.43 | air |  |
| 7 | -16.1 | 1.2 | 1.80518 / 25.42 | element 5 |
| 8 | 38.948 | 6.76 | 1.72916 / 54.68 | element 6 |
| 9 | -25.538 | 0.2 | air |  |
| 10 | -113.515 | 2.27 | 2.001 / 29.13 | element 7 |
| 11 | -45.425 | 0.2 | air |  |
| 12 | 60.466 | 5.42 | 1.72916 / 54.68 | element 8 |
| 13 | -43.382 | 0.7 | air |  |
| 14 | infinity | 0.4 | air | stop |
| 15 | 31.583 | 2.76 | 1.497 / 81.61 | element 9 |
| 16 | 70.705 | 3.77 | air |  |
| 17 | 80.495 | 1.2 | 1.854 / 40.39 | element 10, asphere |
| 18 | 21.402 | 8.42 | air | asphere |
| 19 | 59.511 | 6.44 | 1.43875 / 94.93 | element 11 |
| 20 | -27.694 | 0.2 | air |  |
| 21 | 126.85 | 3.39 | 1.58313 / 59.38 | element 12 |
| 22 | -46.638 | 0.2 | air |  |
| 23 | 56.417 | 2.63 | 1.43875 / 94.93 | element 13 |
| 24 | -173.464 | 2.57 | air |  |
| 25 | -52.866 | 1.5 | 1.84666 / 23.78 | element 14 |
| 26 | -335.063 | 11.34 | air |  |
| 27 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.42073E-05 | 1.41551E-08 | -4.10807E-11 |
| 17 | 0 | -2.78668E-05 | 3.74803E-08 | -5.39959E-11 |
| 18 | 0 | -2.14468E-05 | 1.51713E-08 | -9.12361E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.27 | mm | 0.0691 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.47 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
