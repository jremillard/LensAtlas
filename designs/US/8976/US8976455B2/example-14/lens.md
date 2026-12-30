# Projection lens, 18 elements, 10 to 16.4 mm, f/2.48

- lens: US8976455B2/example-14
- source: US8976455B2
- example: Example 14, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 16.4
- f_number: 2.48
- half_field_deg: 27.6 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fujifilm Corporation from the patent "Variable-magnification projection optical
system and projection display device". It has 18 elements with spherical surfaces only. The focal
length is 10 to 16.4 mm at f/2.48, with a half field of 27.6 to 17.6 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d15 | d21 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.48 | 27.6 | 29.0713 | 4.2253 | 2.588 | 0.002204 |
| 2 | 12.81 | 2.48 | not given | 20.5109 | 0.9012 | 14.4725 | 0.004257 |
| 3 | 16.4 | 2.48 | 17.6 | 8.4379 | 0.3626 | 27.0842 | 0.004789 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.6835 | 4.148 | 1.51633 / 64.14 | element 1 |
| 2 | 554.8811 | 0.1296 | air |  |
| 3 | 30.6404 | 1.0885 | 1.7725 / 49.6 | element 2 |
| 4 | 16.4348 | 4.6744 | air |  |
| 5 | -82.0371 | 0.933 | 1.618 / 63.33 | element 3 |
| 6 | 16.8029 | 4.3045 | air |  |
| 7 | -35.5268 | 0.7256 | 1.713 / 53.87 | element 4 |
| 8 | 55.4508 | 1.4132 | air |  |
| 9 | 40.3543 | 0.792 | 1.80518 / 25.42 | element 5 |
| 10 | 22.1112 | 5.7069 | 1.7859 / 44.2 | element 6 |
| 11 | -29.109 | d11 | air |  |
| 12 | -14.2649 | 0.8034 | 1.7725 / 49.6 | element 7 |
| 13 | -74.5529 | 0.7234 | air |  |
| 14 | -40.2855 | 3.6185 | 1.60342 / 38.03 | element 8 |
| 15 | -14.8838 | d15 | air |  |
| 16 | -325.3959 | 3.8751 | 1.497 / 81.54 | element 9 |
| 17 | -20.6531 | 0.2041 | air |  |
| 18 | -23.0649 | 0.8734 | 1.80518 / 25.42 | element 10 |
| 19 | -50.0925 | 0.1294 | air |  |
| 20 | 63.5801 | 2.1786 | 1.6968 / 55.53 | element 11 |
| 21 | -70.4492 | d21 | air |  |
| 22 | infinity | 0.1739 | air | stop |
| 23 | -39.1251 | 0.5183 | 1.48749 / 70.23 | element 12 |
| 24 | 23.1781 | 6.4538 | air |  |
| 25 | 35.1193 | 1.6228 | 1.71736 / 29.52 | element 13 |
| 26 | -65.8813 | 14.4119 | air |  |
| 27 | 24.4471 | 0.6479 | 1.7725 / 49.6 | element 14 |
| 28 | 17.5037 | 0.9646 | air |  |
| 29 | 39.4913 | 2.3103 | 1.497 / 81.61 | element 15 |
| 30 | -27.1504 | 1.3214 | air |  |
| 31 | -19.0473 | 0.508 | 1.8061 / 33.27 | element 16 |
| 32 | 28.8819 | 0.3361 | air |  |
| 33 | 41.89 | 2.8543 | 1.497 / 81.61 | element 17 |
| 34 | -27.7179 | 0.0778 | air |  |
| 35 | 27.9946 | 3.9187 | 1.497 / 81.61 | element 18 |
| 36 | -20.6709 | 5.6825 | air |  |
| 37 | infinity | 30.192 | 1.51633 / 64.14 |  |
| 38 | infinity | 0.7775 | 1.50847 / 61.19 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 12.81 | mm | 0.0512 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 16.4 | mm | 0.0656 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
