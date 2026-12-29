# Zoom lens, 8 elements, 5.51 to 15.82 mm, f/2.8 to 4.35

- lens: US6069743A/example-8
- source: US6069743A
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.51 to 15.82
- f_number: 2.8 to 4.35
- half_field_deg: 33.4 to 11.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 5.51 to 15.82 mm at f/2.8 to 4.35, with a half field of 33.4
to 11.94 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d8 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.51 | 2.8 | 33.4 | 1.157 | 8.238 | 5.647 | 2.073 | 0.994 | 1.107127 |
| 2 | 9.53 | 3.36 | 19.33 | 5.471 | 3.924 | 3.626 | 3.422 | 1.664 | 1.110413 |
| 3 | 15.82 | 4.35 | 11.935 | 8.096 | 1.3 | 0.936 | 4.464 | 3.314 | 1.111812 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.09 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 14.752 | 3.1 | 1.60311 / 60.64 | element 2 |
| 3 | -7692.387 | d3 | air |  |
| 4 | -76.439 | 0.84 | 1.7725 / 49.6 | element 3 |
| 5 | 4.86 | 1.81 | air |  |
| 6 | 18.281 | 1.76 | 1.80518 / 25.42 | element 4 |
| 7 | infinity | d7 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | 7.34 | 2.64 | 1.58913 / 61.18 | element 5, asphere |
| 10 | -22.121 | 0.15 | air |  |
| 11 | 8.024 | 1.97 | 1.72916 / 54.68 | element 6 |
| 12 | 52.493 | 0.15 | air |  |
| 13 | 14.042 | 0.7 | 1.84666 / 23.78 | element 7 |
| 14 | 4.08 | d14 | air |  |
| 15 | 10.182 | 1.74 | 1.58913 / 61.14 | element 8, asphere |
| 16 | 1133.033 | d16 | air |  |
| 17 | infinity | 1.2 | 1.54771 / 62.84 |  |
| 18 | infinity | 1 | 1.51633 / 64.14 |  |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 1 | 1.51633 / 64.14 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -5.8146E-04 | -3.5256E-07 | -1.11E-06 | 9.7216E-09 |
| 9 | -0.2184 | -5.1506E-04 | -2.2707E-06 | 2.5686E-07 | -1.0482E-08 |
| 15 | 0 | -2.263E-04 | 1.7763E-05 | -1.5096E-06 | 9.3766E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.51 | mm | 0.022 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.11 | mm | 0.006 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 9.53 | mm | 0.0381 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.11 | mm | 0.006 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 15.82 | mm | 0.0633 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.11 | mm | 0.00791 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
