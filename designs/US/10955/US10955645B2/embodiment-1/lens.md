# Camera lens, 10 elements, 8.493 mm, f/2.8

- lens: US10955645B2/embodiment-1
- source: US10955645B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.493
- f_number: 2.8
- half_field_deg: 44.22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly". It
has 10 elements and 4 aspheric surfaces. The focal length is 8.493 mm at f/2.8, with a half field of
44.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.324 | 0.982 | 1.688 / 50.1 | element 1 |
| 2 | 7.212 | 2.096 | air |  |
| 3 | 9 | 1.339 | 1.535 / 55.7 | element 2, asphere |
| 4 | 4.905 | 4.441 | air | asphere |
| 5 | -22.881 | 0.8 | 1.487 / 70.4 | element 3 |
| 6 | -64.146 | 0.5 | air |  |
| 7 | 22.763 | 1.991 | 1.753 / 29.5 | element 4 |
| 8 | -7222.532 | 3.669 | air |  |
| 9 | 23.501 | 1.953 | 1.744 / 44.9 | element 5 |
| 10 | -23.501 | 0.8 | 1.637 / 34.7 | element 6 |
| 11 | 19.608 | 0.544 | air |  |
| 12 | infinity | 0.955 | air | stop |
| 13 | 11.729 | 2.49 | 1.664 / 53.1 | element 7 |
| 14 | -22.324 | 0.809 | air |  |
| 15 | 23.511 | 2.813 | 1.62 / 60.3 | element 8 |
| 16 | -9.497 | 0.8 | 1.755 / 27.6 | element 9 |
| 17 | 18.479 | 0.844 | air |  |
| 18 | 126.647 | 1.645 | 1.535 / 55.7 | element 10, asphere |
| 19 | -21.754 | 2 | air | asphere |
| 20 | infinity | 0.84 | 1.517 / 64.2 |  |
| 21 | infinity | 7 | air |  |
| 22 | infinity | 0.5 | 1.517 / 64.2 |  |
| 23 | infinity | 1.189 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.2311 | -1.4323E-05 | -2.4921E-06 | -1.581E-08 |
| 4 | -0.56174 | 1.8971E-04 | -2.3359E-06 | -1.0542E-08 |
| 18 | -325.25 | -2.2475E-04 | 1.9005E-06 | -2.2281E-07 |
| 19 | 0 | 3.9989E-04 | 6.2943E-06 | -1.2174E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.493 | mm | 0.034 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  focal length.
