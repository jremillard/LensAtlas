# Zoom lens, 5 elements, 5.23086 to 16.19444 mm, f/2.4099 to 4.5

- lens: US7212242B2/example-2
- source: US7212242B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.23086 to 16.19444
- f_number: 2.4099 to 4.5
- half_field_deg: 32.405 to 11.585
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 5
elements and 3 aspheric surfaces. The focal length is 5.23086 to 16.19444 mm at f/2.4099 to 4.5,
with a half field of 32.405 to 11.585 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 5.23086 | 2.4099 | 32.405 | 18.04672 | 2.7924 | 3.169 |
| 2 | 9.31792 | 3.2607 | 19.61 | 7.98753 | 9.2 | 1.86959 |
| 3 | 16.19444 | 4.5 | 11.585 | 1.45849 | 16.71529 | 1.81786 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1148.3249 | 1.2 | 1.8061 / 40.92 | element 1 |
| 2 | 6.1717 | 3.776 | air | asphere |
| 3 | 15.4134 | 1.5933 | 1.84666 / 23.78 | element 2 |
| 4 | 70.9107 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 6.0352 | 5.2334 | 1.72916 / 54.68 | element 3, asphere |
| 7 | -13.5021 | 0.1639 | air |  |
| 8 | -69.412 | 0.8 | 1.84666 / 23.78 | element 4 |
| 9 | 6.8167 | d9 | air | asphere |
| 10 | 34.9998 | 1.5217 | 1.72916 / 54.68 | element 5 |
| 11 | -32.6791 | d11 | air |  |
| 12 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 13 | infinity | 0.8 | air |  |
| 14 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.1669E-04 | -7.715E-06 | 1.6525E-07 | -1.2782E-08 |
| 6 | 0 | -2.1967E-04 | -1.5855E-05 | 7.1172E-07 | -4.6968E-08 |
| 9 | 0 | 1.7941E-03 | 3.4075E-05 | 1.1892E-05 | -6.1232E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.23086 | mm | 0.0209 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.31792 | mm | 0.0373 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 16.19444 | mm | 0.0648 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
