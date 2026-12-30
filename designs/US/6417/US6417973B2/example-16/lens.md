# Zoom lens, 7 elements, 4.503 to 12.9 mm, f/2.409 to 4.33

- lens: US6417973B2/example-16
- source: US6417973B2
- example: Example 16, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.503 to 12.9
- f_number: 2.409 to 4.33
- half_field_deg: 29 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
7 elements and 3 aspheric surfaces. The focal length is 4.503 to 12.9 mm at f/2.409 to 4.33, with a
half field of 29 to 11 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.50325 | 2.4094 | 29 | 13.28426 | 2.53628 | 0.92173 | 1.208916 |
| 2 | 8.68909 | 3.2779 | 16.1 | 3.9656 | 7.0977 | 1.54147 | 1.208198 |
| 3 | 12.89876 | 4.3298 | 11 | 1.5 | 13.37693 | 0.98679 | 1.207794 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.6805 | 0.7 | 1.8061 / 40.92 | element 1 |
| 2 | 5.3858 | 2 | air | asphere |
| 3 | 53.1437 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | 9.7714 | 0.6 | air |  |
| 5 | 7.5402 | 1.8 | 1.84666 / 23.78 | element 3 |
| 6 | 14.1942 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 4.9282 | 2.5 | 1.8061 / 40.92 | element 4, asphere |
| 9 | -97.2877 | 0.2 | air |  |
| 10 | -10.3515 | 0.7 | 1.84666 / 23.78 | element 5 |
| 11 | 9.5288 | 2 | 1.6935 / 53.21 | element 6 |
| 12 | 486.8769 | d12 | air | asphere |
| 13 | 19.373 | 1.8 | 1.60311 / 60.64 | element 7 |
| 14 | -15.6402 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.6043E-04 | 1.748E-05 | -8.2296E-07 |
| 8 | 0 | 4.6735E-04 | 5.7258E-06 | 3.2901E-06 |
| 12 | 0 | 3.7339E-03 | -3.6398E-05 | 4.5323E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50325 | mm | 0.018 | printed | lens table of Example 16 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2089 | mm | 0.006 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 8.68909 | mm | 0.0348 | printed | lens table of Example 16 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2089 | mm | 0.006 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 12.89876 | mm | 0.0516 | printed | lens table of Example 16 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2089 | mm | 0.00645 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
