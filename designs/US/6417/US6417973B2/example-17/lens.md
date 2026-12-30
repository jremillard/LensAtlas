# Zoom lens, 7 elements, 4.513 to 12.897 mm, f/2.61 to 4.49

- lens: US6417973B2/example-17
- source: US6417973B2
- example: Example 17, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.513 to 12.897
- f_number: 2.61 to 4.49
- half_field_deg: 29 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It
has 7 elements and 3 aspheric surfaces. The focal length is 4.513 to 12.897 mm at f/2.61 to 4.49,
with a half field of 29 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.51347 | 2.6082 | 29 | 12.5915 | 2.53628 | 0.92173 | 1.209637 |
| 2 | 8.68762 | 3.4008 | 16.1 | 3.9697 | 7.22258 | 1.5074 | 1.209933 |
| 3 | 12.8966 | 4.4891 | 11 | 1.5 | 13.31431 | 0.99736 | 1.209427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.1913 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 4.6149 | 2 | air | asphere |
| 3 | 8.105 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 16.5728 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 5.7305 | 2.5 | 1.8061 / 40.92 | element 3, asphere |
| 7 | -12 | 0.7 | 1.84666 / 23.78 | element 4 |
| 8 | 12.1053 | 0.5 | air |  |
| 9 | 11.4889 | 0.7 | 1.801 / 34.97 | element 5 |
| 10 | 5.4 | 2 | 1.6935 / 53.21 | element 6 |
| 11 | 16.7663 | d11 | air | asphere |
| 12 | 38.7731 | 1.8 | 1.65844 / 50.88 | element 7 |
| 13 | -15.0285 | d13 | air |  |
| 14 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 15 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.0782E-03 | 2.8661E-05 | -4.2769E-06 |
| 6 | 0 | -2.4989E-05 | -1.3301E-05 | 4.1349E-07 |
| 11 | 0 | 2.7617E-03 | -4.5942E-05 | 2.1334E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51347 | mm | 0.0181 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 8.68762 | mm | 0.0348 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 12.8966 | mm | 0.0516 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
