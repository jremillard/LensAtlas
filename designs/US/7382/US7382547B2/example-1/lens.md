# Zoom lens, 8 elements, 7.32 to 20.95 mm, f/1.86 to 3.86

- lens: US7382547B2/example-1
- source: US7382547B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.32 to 20.95
- f_number: 1.86 to 3.86
- half_field_deg: 33.275 to 11.845
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system". It has 8 elements and 9
aspheric surfaces. The focal length is 7.32 to 20.95 mm at f/1.86 to 3.86, with a half field of
33.27 to 11.85 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 7.32 | 1.86 | 33.275 | 19.41 | 2.74 | 1.12 | 2.42 |
| 2 | 12.4 | 2.57 | 19.5 | 10.28 | 5.59 | 4.3 | 1.2 |
| 3 | 20.95 | 3.86 | 11.845 | 5.74 | 14.38 | 5.22 | 0.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.164 | 0.9 | 1.51633 / 64.14 | element 1, asphere |
| 2 | 13.285 | 1.8 | 1.83918 / 23.85 | element 2 |
| 3 | 17.066 | d3 | air | asphere |
| 4 | 13.962 | 2.2 | 1.7432 / 49.34 | element 3, asphere |
| 5 | -25.345 | 0.1 | air | asphere |
| 6 | 6.022 | 2.89 | 1.8061 / 40.92 | element 4, asphere |
| 7 | 119.085 | 0.5 | 2.00069 / 25.46 | element 5 |
| 8 | 4.353 | 1.72 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -8.9 | 0.8 | 1.92286 / 18.9 | element 6 |
| 11 | -12.685 | 0.18 | air |  |
| 12 | 64.569 | 2.55 | 1.8061 / 40.92 | element 7, asphere |
| 13 | -13.461 | d13 | air | asphere |
| 14 | -11.384 | 1 | 1.52542 / 55.78 | element 8, asphere |
| 15 | -6.418 | d15 | air | asphere |
| 16 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.69 | 1.00171E-04 | -1.63342E-07 | 0 | 2.47553E-12 |
| 3 | -2.051 | 8.63337E-05 | -3.14892E-08 | 7.47008E-09 | 0 |
| 4 | -0.478 | -1.21096E-04 | 2.15656E-06 | -1.23897E-07 | 1.80977E-09 |
| 5 | -8.737 | -3.31436E-05 | -1.24138E-06 | -6.21293E-09 | 5.65326E-10 |
| 6 | 0.224 | -2.71845E-05 | -6.16672E-06 | 1.14404E-07 | -6.55772E-09 |
| 12 | -511.997 | -1.3564E-04 | -9.45635E-06 | -1.55393E-07 | 0 |
| 13 | 0.91 | -1.7159E-04 | -7.55572E-06 | -1.11729E-08 | -1.29134E-09 |
| 14 | -0.773 | -1.36202E-03 | 7.62379E-05 | 0 | 0 |
| 15 | 0 | 0 | 7.95903E-05 | 1.49209E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.32 | mm | 0.0293 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 12.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 20.95 | mm | 0.0838 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
