# Zoom lens, 6 elements, 5.20857 to 16.19691 mm, f/2.5577 to 4.5

- lens: US7212242B2/example-1
- source: US7212242B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.20857 to 16.19691
- f_number: 2.5577 to 4.5
- half_field_deg: 32.515 to 11.585
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 6
elements and 3 aspheric surfaces. The focal length is 5.20857 to 16.19691 mm at f/2.5577 to 4.5,
with a half field of 32.515 to 11.585 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.20857 | 2.5577 | 32.515 | 18.99871 | 3.77564 | 2.44254 |
| 2 | 9.31762 | 3.3111 | 19.61 | 7.84626 | 8.60826 | 1.88102 |
| 3 | 16.19691 | 4.5 | 11.585 | 1.45849 | 15.35061 | 1.8551 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.2927 | 0.8 | 1.8061 / 40.92 | element 1 |
| 2 | 9.0883 | 0.6148 | air | asphere |
| 3 | 14.1944 | 0.8334 | 1.7725 / 49.6 | element 2 |
| 4 | 6.9111 | 2.8837 | air |  |
| 5 | 10.5856 | 1.7959 | 1.84666 / 23.78 | element 3 |
| 6 | 20.0441 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 5.4545 | 3.7931 | 1.72916 / 54.68 | element 4, asphere |
| 9 | -20.9087 | 0.0998 | air |  |
| 10 | 47.4258 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 6.1276 | d11 | air | asphere |
| 12 | 18.7959 | 1.4434 | 1.72916 / 54.68 | element 6 |
| 13 | 551.0655 | d13 | air |  |
| 14 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.0473E-04 | -6.7749E-08 | -7.7201E-08 | 3.8688E-10 |
| 8 | 0 | -1.6034E-04 | -1.707E-05 | 8.1032E-07 | -7.1759E-08 |
| 11 | 0 | 1.9918E-03 | 6.2296E-05 | 1.1863E-05 | -1.3691E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.20857 | mm | 0.0208 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 9.31762 | mm | 0.0373 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 16.19691 | mm | 0.0648 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
