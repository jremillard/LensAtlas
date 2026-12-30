# Zoom lens, 7 elements, 4.52278 to 13.03552 mm, f/2.5133 to 4.5

- lens: US6538824B1/example-4
- source: US6538824B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.52278 to 13.03552
- f_number: 2.5133 to 4.5
- half_field_deg: 31.9 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
7 elements and 3 aspheric surfaces. The focal length is 4.52278 to 13.03552 mm at f/2.5133 to 4.5,
with a half field of 31.9 to 12.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.52278 | 2.5133 | 31.9 | 13.53208 | 2.14294 | 0.84554 | 1.2005 |
| 2 | 7.10855 | 3.1531 | 21.6 | 7.42223 | 6.24423 | 0.45979 | 1.2005 |
| 3 | 13.03552 | 4.5 | 12.2 | 2 | 14.00455 | 0.24109 | 1.2005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35980 | 0.8 | 1.6935 / 53.21 | element 1 |
| 2 | 18.1592 | 0.493 | air | asphere |
| 3 | 22.4692 | 0.8 | 1.7432 / 49.34 | element 2 |
| 4 | 5.398 | 1.5765 | air |  |
| 5 | 7.2381 | 1.72 | 1.84666 / 23.78 | element 3 |
| 6 | 13.8584 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 4.229112 | 2.9761 | 1.8061 / 40.92 | element 4, asphere |
| 9 | -12150 | 0.5 | 1.84666 / 23.78 | element 5 |
| 10 | 3.2233 | 0.6831 | air |  |
| 11 | 5.4229 | 1.4251 | 1.6935 / 53.21 | element 6 |
| 12 | 40.7916 | d12 | air | asphere |
| 13 | 25.5987 | 1.9952 | 1.8061 / 40.92 | element 7 |
| 14 | -16.8356 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.1603E-04 | -3.9521E-06 | 6.0589E-08 |
| 8 | 0 | -5.1306E-04 | 1.848E-08 | -4.073E-06 |
| 12 | 0 | 1.0356E-03 | 2.4472E-06 | 4.4957E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.52278 | mm | 0.0181 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 7.10855 | mm | 0.0284 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 13.03552 | mm | 0.0521 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
