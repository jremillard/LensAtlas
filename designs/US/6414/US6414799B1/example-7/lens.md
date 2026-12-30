# Zoom lens, 14 elements, 9.172 to 35.299 mm, f/2 to 2.49

- lens: US6414799B1/example-7
- source: US6414799B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.172 to 35.299
- f_number: 2 to 2.49
- half_field_deg: 33.7 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens, and image pickup device using
the same". It has 14 elements and 2 aspheric surfaces. The focal length is 9.172 to 35.299 mm at f/2
to 2.49, with a half field of 33.7 to 9.5 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d19 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.172 | 2 | 33.7 | 1.18 | 29.73 | 12.41 | 6.77 | 5.81 | 1.235911 |
| 2 | 18.399 | 2.15 | 17.7 | 18.24 | 12.67 | 9.05 | 7.11 | 8.82 | 1.243495 |
| 3 | 35.299 | 2.49 | 9.5 | 28.42 | 2.5 | 2.67 | 9.47 | 12.85 | 1.234631 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.862 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 58.673 | 7.09 | 1.618 / 63.33 | element 2 |
| 3 | 1197.278 | 0.2 | air |  |
| 4 | 44.543 | 5.59 | 1.60311 / 60.64 | element 3 |
| 5 | 111.982 | d5 | air |  |
| 6 | 83.735 | 1.85 | 1.757 / 47.82 | element 4 |
| 7 | 12.683 | 6.33 | air |  |
| 8 | -443.913 | 1.3 | 1.84666 / 23.78 | element 5 |
| 9 | 40.535 | 2.99 | air |  |
| 10 | -91.243 | 1.2 | 1.48749 / 70.21 | element 6 |
| 11 | 18.95 | 4.23 | 1.80518 / 25.42 | element 7 |
| 12 | -716.067 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 40.253 | 2.1 | 1.84666 / 23.78 | element 8 |
| 15 | 126.102 | 2.34 | air |  |
| 16 | 18.77 | 3 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -352.754 | 0.15 | air |  |
| 18 | 29.237 | 1.12 | 1.80518 / 25.42 | element 10 |
| 19 | 14.039 | d19 | air |  |
| 20 | -12.238 | 1.1 | 1.80518 / 25.42 | element 11 |
| 21 | -39.65 | 3.29 | 1.618 / 63.33 | element 12 |
| 22 | -13.82 | 0.15 | air |  |
| 23 | 66.972 | 3.28 | 1.497 / 81.54 | element 13 |
| 24 | -39.739 | 0.15 | air |  |
| 25 | 85.005 | 2.7 | 1.6935 / 53.2 | element 14 |
| 26 | -90.004 | d26 | air | asphere |
| 27 | infinity | 17 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 30 | infinity | 1 | air |  |
| 31 | infinity | 0.75 | 1.523 / 55 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.3998E-05 | -3.59212E-08 | 2.09088E-10 | -1.47843E-12 |
| 26 | 0 | 6.50753E-06 | -7.11091E-09 | 8.54427E-11 | -9.41415E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.172 | mm | 0.0367 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 18.399 | mm | 0.0736 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 35.299 | mm | 0.141 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The Abbe numbers of elements 11 to 13 and of the last plate are from US6646814B2, which prints the
  same lens; this text has lost them or prints 755 for 55.
