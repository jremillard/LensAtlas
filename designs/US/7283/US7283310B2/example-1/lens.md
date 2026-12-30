# Zoom lens, 10 elements, 8.026 to 38.83 mm, f/2.88 to 4.39

- lens: US7283310B2/example-1
- source: US7283310B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.026 to 38.83
- f_number: 2.88 to 4.39
- half_field_deg: 30.46 to 6.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and imaging system incorporating it".
It has 10 elements and 4 aspheric surfaces. The focal length is 8.026 to 38.83 mm at f/2.88 to 4.39.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 8.026 | 2.88 | 30.46 | 0.8 | 18.16 | 8.63 | 2.68 |
| 2 | 17.475 | 3.34 | 14.51 | 10.39 | 6.64 | 10.11 | 5.7 |
| 3 | 38.83 | 4.39 | 6.43 | 19.17 | 1.67 | 19.99 | 3.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.052 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 18.749 | 3.2 | 1.713 / 53.87 | element 2 |
| 3 | 129.413 | d3 | air |  |
| 4 | 44.225 | 0.9 | 1.883 / 40.76 | element 3 |
| 5 | 8.187 | 2.5 | air |  |
| 6 | infinity | 0.85 | 1.883 / 40.76 | element 4 |
| 7 | 15.273 | 1.09 | air |  |
| 8 | 13.756 | 2 | 1.92286 / 20.88 | element 5 |
| 9 | 56.639 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 13.96 | 2 | 1.7433 / 49.33 | element 6, asphere |
| 12 | -35.983 | 0.5 | air | asphere |
| 13 | 6.486 | 2.25 | 1.6968 / 55.53 | element 7 |
| 14 | 21.204 | 0.01 | 1.56384 / 60.67 | element 8 |
| 15 | 21.204 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | 4.83 | d16 | air |  |
| 17 | 11.548 | 2.74 | 1.52542 / 55.78 | element 10, asphere |
| 18 | 218.908 | d18 | air | asphere |
| 19 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | -0.392 | -5.42519E-05 | -7.99687E-06 | 6.60675E-07 | -1.95317E-08 | -1.43708E-10 | 6.12273E-12 |
| 12 | 0 | 4.18583E-06 | -9.94224E-06 | 8.61195E-07 | -2.49912E-08 | -1.43708E-10 | 6.12273E-12 |
| 17 | 0 | -2.11365E-04 | -2.70713E-06 | 3.4836E-07 | -1.13679E-08 | -1.43708E-10 | 6.12273E-12 |
| 18 | 0 | -2.44874E-04 | 6.46769E-06 | -2.13764E-07 | -7.27999E-11 | 3.7289E-11 | -6.98251E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.026 | mm | 0.0321 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 17.475 | mm | 0.0699 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 38.83 | mm | 0.155 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
