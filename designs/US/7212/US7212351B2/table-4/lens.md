# Zoom lens, 7 elements, 6.319 to 18.769 mm, f/3.38 to 6.39

- lens: US7212351B2/table-4
- source: US7212351B2
- example: Table 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.319 to 18.769
- f_number: 3.38 to 6.39
- half_field_deg: 31.15 to 10.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 7 elements and 4 aspheric surfaces. The focal length is 6.319 to 18.769 mm
at f/3.38 to 6.39. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.319 | 3.382 | 31.15 | 9.251 | 3.962 | 1.167 |
| 2 | 10.979 | 4.414 | 18.1 | 3.116 | 4.13 | 3.494 |
| 3 | 18.769 | 6.386 | 10.75 | 0.237 | 3.859 | 8.484 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.73 | 0.6 | 1.83481 / 42.71 | element 1 |
| 2 | 4.622 | 1.111 | air |  |
| 3 | 8.641 | 1.5 | 1.80518 / 25.42 | element 2 |
| 4 | 39.11 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.458 | 1.5 | 1.52249 / 59.84 | element 3 |
| 7 | -8.009 | 0.55 | 1.7847 / 26.29 | element 4 |
| 8 | 161.908 | 0.216 | air |  |
| 9 | -8.729 | 2.169 | 1.58313 / 59.38 | element 5, asphere |
| 10 | -4.823 | d10 | air | asphere |
| 11 | -7.616 | 1.5 | 1.80518 / 25.42 | element 6, asphere |
| 12 | -6.745 | 0.8 | 1.717 / 47.92 | element 7 |
| 13 | 29.092 | d13 | air |  |
| 14 | infinity | 0.86 | 1.53996 / 59.45 |  |
| 15 | infinity | 0.27 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.67 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.953E-04 | -2.9044E-05 | 1.3306E-06 | -1.3015E-07 |
| 9 | 0 | -3.3861E-03 | 3.7892E-04 | 3.7139E-05 | 0 |
| 10 | 0 | 2.3875E-03 | 3.1323E-04 | 7.182E-05 | -2.8424E-06 |
| 11 | -4.684 | -1.327E-03 | -9.3731E-05 | 5.0609E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.319 | mm | 0.0253 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 10.979 | mm | 0.0439 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 18.769 | mm | 0.0751 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
