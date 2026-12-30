# Zoom lens, 12 elements, 5.07 to 25.39 mm, f/3.57 to 5.1

- lens: US7593168B2/example-3
- source: US7593168B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 25.39
- f_number: 3.57 to 5.1
- half_field_deg: 41 to 8.775
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus using the
same". It has 12 elements and 7 aspheric surfaces. The focal length is 5.07 to 25.39 mm at f/3.57 to
5.1, with a half field of 41 to 8.775 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.57 | 41 | 0.62 | 9.57 | 5.28 | 1.2 | 1.5 | 6.39 |
| 2 | 11.09 | 3.96 | 18.755 | 5.96 | 4.22 | 2.89 | 3.59 | 2.97 | 4.94 |
| 3 | 25.39 | 5.1 | 8.775 | 9.7 | 0.5 | 2 | 4.46 | 7.33 | 0.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -171.414 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 12.36 | 2.03 | air |  |
| 3 | infinity | 11 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 42.941 | 2.48 | 1.58913 / 61.25 | element 2, asphere |
| 6 | -17.599 | 0.1 | air | asphere |
| 7 | 15.973 | 2.27 | 1.603 / 65.44 | element 3 |
| 8 | -66.903 | d8 | air |  |
| 9 | -32.405 | 0.5 | 1.883 / 40.76 | element 4 |
| 10 | 10.584 | 0.49 | air |  |
| 11 | 49.067 | 1.78 | 1.92286 / 20.88 | element 5 |
| 12 | -9.718 | 0.5 | 1.864 / 40.6 | element 6 |
| 13 | 12.985 | d13 | air | asphere |
| 14 | 9.986 | 1.7 | 1.77377 / 47.17 | element 7, asphere |
| 15 | 93.032 | 0.9 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 17.478 | 2.38 | 1.7725 / 49.6 | element 8 |
| 18 | -7.749 | 0.5 | 1.84666 / 23.78 | element 9 |
| 19 | -20.309 | d19 | air |  |
| 20 | 12.463 | 1.9 | 1.618 / 63.33 | element 10 |
| 21 | -11.992 | 0.48 | 1.90366 / 31.31 | element 11 |
| 22 | 5.758 | d22 | air |  |
| 23 | 94.554 | 2.53 | 1.58913 / 61.25 | element 12, asphere |
| 24 | -8.121 | d24 | air | asphere |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.40535E-05 | 3.26252E-09 | -1.7881E-08 | 3.53604E-10 |
| 6 | 0 | 2.30715E-06 | 5.89656E-08 | -2.10203E-08 | 3.56766E-10 |
| 13 | 0 | -3.36249E-04 | 7.37961E-06 | -5.03569E-07 | 0 |
| 14 | 0 | 7.55392E-04 | 4.14745E-05 | -7.71406E-07 | 1.34142E-07 |
| 15 | 0 | 1.16498E-03 | 4.46239E-05 | 4.42626E-07 | 2.14083E-07 |
| 23 | 0 | 9.85556E-05 | 7.62351E-06 | -1.3805E-07 | -2.22912E-08 |
| 24 | 0 | 2.32658E-04 | 1.72768E-06 | -6.21917E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.09 | mm | 0.0444 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 25.39 | mm | 0.102 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
