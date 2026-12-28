# Camera lens, 13 elements, 17.27 mm, f/1.29

- lens: US10191253B2/example-4
- source: US10191253B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.27
- f_number: 1.29
- half_field_deg: 36.48
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPRATION from the patent "Single focus optical system and optical
apparatus using the same". It has 13 elements and 4 aspheric surfaces. The focal length is 17.27 mm
at f/1.29, with a half field of 36.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.946 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 14.406 | 9.15 | air |  |
| 3 | 130.753 | 1.2 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 27.135 | 0.76 | air | asphere |
| 5 | 28.653 | 6.18 | 2.00069 / 25.46 | element 3 |
| 6 | -33.821 | 1.2 | 1.58144 / 40.75 | element 4 |
| 7 | 20.407 | 5.07 | air |  |
| 8 | -25.734 | 1.2 | 1.80518 / 25.42 | element 5 |
| 9 | 25 | 6.18 | 1.6968 / 55.53 | element 6 |
| 10 | -35.122 | 0.2 | air |  |
| 11 | 63.389 | 5.66 | 1.72916 / 54.68 | element 7 |
| 12 | -31.891 | 0.7 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 35.85 | 2.94 | 1.497 / 81.61 | element 8 |
| 15 | 244.348 | 2.62 | air |  |
| 16 | 92.337 | 1.2 | 1.854 / 40.39 | element 9, asphere |
| 17 | 25.577 | 9.83 | air | asphere |
| 18 | 54.229 | 4.71 | 1.59522 / 67.74 | element 10 |
| 19 | -43.438 | 0.2 | air |  |
| 20 | 30.927 | 5.69 | 2.001 / 29.13 | element 11 |
| 21 | -89.137 | 1.2 | 1.80518 / 25.42 | element 12 |
| 22 | 18.359 | 1.76 | air |  |
| 23 | 36.962 | 2.79 | 1.72916 / 54.68 | element 13 |
| 24 | 1389.522 | 11.49 | air |  |
| 25 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.99067E-05 | 6.32029E-09 | -1.75482E-10 |
| 4 | 0 | -5.579E-06 | -7.59483E-09 | -1.60555E-10 |
| 16 | 0 | -2.381E-06 | 4.81486E-09 | -7.43803E-14 |
| 17 | 0 | 3.21789E-06 | 3.58266E-09 | 7.48716E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.27 | mm | 0.0691 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.48 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
