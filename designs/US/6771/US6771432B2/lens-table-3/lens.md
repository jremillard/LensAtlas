# Zoom lens, 8 elements, 6.007 to 17.998 mm, f/2.75 to 4.03

- lens: US6771432B2/lens-table-3
- source: US6771432B2
- example: Lens table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.007 to 17.998
- f_number: 2.75 to 4.03
- half_field_deg: 32.4 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 8 elements and 4 aspheric surfaces. The focal length is 6.007 to 17.998 mm at
f/2.75 to 4.03, with a half field of 32.4 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.00728 | 2.7463 | 32.4 | 0.79769 | 13.61214 | 7.70485 | 1.69969 | 3.74084 |
| 2 | 10.39935 | 3.3017 | 18.9 | 7.29414 | 7.11013 | 4.37777 | 5.42936 | 3.33843 |
| 3 | 17.9983 | 4.0273 | 11 | 13.01239 | 1.39751 | 1.19903 | 10.44566 | 1.50064 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.4475 | 1 | 1.80518 / 25.42 | element 1 |
| 2 | 10.0029 | 2.8 | air |  |
| 3 | infinity | 12 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 40.9109 | 3.1 | 1.7725 / 49.6 | element 2 |
| 6 | -18.5523 | d6 | air |  |
| 7 | -27.7365 | 0.9 | 1.8061 / 40.92 | element 3 |
| 8 | 6.1675 | 0.6 | air | asphere |
| 9 | 7.8689 | 2.5 | 1.7552 / 27.51 | element 4 |
| 10 | 541.913 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 6.8303 | 2.2 | 1.7432 / 49.34 | element 5, asphere |
| 13 | -168.3254 | 0.15 | air | asphere |
| 14 | 10.3767 | 2.5 | 1.60311 / 60.64 | element 6 |
| 15 | -100 | 0.7 | 1.84666 / 23.78 | element 7 |
| 16 | 4.2552 | d16 | air |  |
| 17 | 6.4363 | 2 | 1.58313 / 59.38 | element 8, asphere |
| 18 | 16.8235 | d18 | air |  |
| 19 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.3596 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.1223E-04 | -3.9476E-06 | -2.3492E-07 |
| 12 | 0 | -9.9966E-05 | -4.877E-06 | 7.8835E-07 |
| 13 | 0 | 1.6853E-04 | 4.2908E-06 | 8.3613E-07 |
| 17 | 0 | -3.5205E-04 | -1.4117E-06 | -1.1635E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.00728 | mm | 0.024 | printed | lens table of Lens table 3 in text.md |
| f_2 | focal length | position 2 | 10.39935 | mm | 0.0416 | printed | lens table of Lens table 3 in text.md |
| f_3 | focal length | position 3 | 17.9983 | mm | 0.072 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
