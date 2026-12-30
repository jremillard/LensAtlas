# Zoom lens, 14 elements, 9.1 to 36 mm, f/2.04 to 2.63

- lens: US6646814B2/example-6
- source: US6646814B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.1 to 36
- f_number: 2.04 to 2.63
- half_field_deg: 34 to 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens, and image pickup device using
the same". It has 14 elements and 2 aspheric surfaces. The focal length is 9.1 to 36 mm at f/2.04 to
2.63, with a half field of 34 to 9.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d19 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.1 | 2.04 | 34 | 1 | 28.505 | 12.56 | 7.123 | 1.517 | 1.28975 |
| 2 | 18.1 | 2.107 | 17.8 | 18.301 | 11.203 | 10.025 | 6.596 | 4.579 | 1.290317 |
| 3 | 36 | 2.628 | 9.2 | 27.797 | 1.708 | 1.5 | 9.873 | 9.828 | 1.2899 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.1673 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 44.5542 | 7.2897 | 1.618 / 63.33 | element 2 |
| 3 | 175.2786 | 0.15 | air |  |
| 4 | 58.1396 | 5.1545 | 1.788 / 47.37 | element 3 |
| 5 | 217.1676 | d5 | air |  |
| 6 | 55.6725 | 1.9 | 1.7725 / 49.6 | element 4 |
| 7 | 12.4573 | 8.188 | air |  |
| 8 | -59.8148 | 1.3 | 1.48749 / 70.21 | element 5 |
| 9 | 15.009 | 4.1 | 1.80518 / 25.42 | element 6 |
| 10 | 60.0263 | 1.9444 | air |  |
| 11 | -43.8555 | 1.4328 | 1.84666 / 23.78 | element 7 |
| 12 | -73.9217 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 63.0119 | 2.8541 | 1.84666 / 23.78 | element 8 |
| 15 | 106.3279 | 1.7565 | air |  |
| 16 | 23.37 | 3.302 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -80.2704 | 0.15 | air |  |
| 18 | 39.1893 | 1.1258 | 1.80518 / 25.42 | element 10 |
| 19 | 20.1784 | d19 | air |  |
| 20 | -14.6859 | 1.0353 | 1.69895 / 30.13 | element 11 |
| 21 | -773.673 | 3.449 | 1.618 / 63.33 | element 12 |
| 22 | -18.5002 | 0.15 | air |  |
| 23 | 56.1147 | 3.6472 | 1.618 / 63.33 | element 13 |
| 24 | -29.5271 | 0.15 | air |  |
| 25 | 90.5592 | 1.8358 | 1.6935 / 53.2 | element 14, asphere |
| 26 | 541.461 | d26 | air |  |
| 27 | infinity | 24 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 1.57 | 1.54771 / 62.84 |  |
| 30 | infinity | 1 | air |  |
| 31 | infinity | 0.8 | 1.523 / 55 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.4804E-05 | -3.2374E-08 | 5.5973E-10 | -3.8332E-12 |
| 25 | 0 | -1.0687E-05 | 9.9935E-09 | -3.8275E-10 | 1.6374E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 18.1 | mm | 0.0724 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints r9 = 15.09. US6414799B1 prints the same lens with 15.009, and only that gives all
  three focal lengths (9.100, 18.100 and 36.000) and the printed image distance of 1.290.
