# Zoom lens, 8 elements, 39.28 to 120.82 mm, f/5.6 to 12.8

- lens: US6608970B1/lens-table-3
- source: US6608970B1
- example: Lens table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.28 to 120.82
- f_number: 5.6 to 12.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera using the
same". It has 8 elements and 2 aspheric surfaces. The focal length is 39.28 to 120.82 mm at f/5.6 to
12.8. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.28 | 5.6 | not given | 10.03 | 8.060714 |
| 2 | 68.8 | 8 | not given | 4.8 | 30.002162 |
| 3 | 120.82 | 12.8 | not given | 1.81 | 68.636487 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.8941 | 2.6996 | 1.56384 / 60.67 | element 1 |
| 2 | 844.3921 | 1.5 | air |  |
| 3 | -16.2341 | 3.0999 | 1.83481 / 42.72 | element 2 |
| 4 | 26.6 | 3.7093 | 1.48749 / 70.23 | element 3 |
| 5 | -13.0263 | 0.2 | air |  |
| 6 | 53.0097 | 3.1619 | 1.54072 / 47.23 | element 4 |
| 7 | -10.669 | 1.6 | 1.816 / 46.62 | element 5 |
| 8 | -17.7 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -36.2094 | 2.852 | 1.58423 / 30.49 | element 6, asphere |
| 11 | -22.0119 | 2.6385 | air | asphere |
| 12 | -10.1006 | 1.3 | 1.52542 / 55.78 | element 7 |
| 13 | -15.3934 | 2.9406 | air |  |
| 14 | -10.4837 | 1.5 | 1.72916 / 54.68 | element 8 |
| 15 | -32.0284 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.0801E-04 | -9.9814E-07 | 2.161E-08 | -1.8577E-10 |
| 11 | 0 | -5.1159E-07 | -1.7303E-06 | 1.9012E-08 | -2.6971E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.28 | mm | 0.157 | printed | lens table of Lens table 3 in text.md |
| f_2 | focal length | position 2 | 68.8 | mm | 0.275 | printed | lens table of Lens table 3 in text.md |
| f_3 | focal length | position 3 | 120.82 | mm | 0.483 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
