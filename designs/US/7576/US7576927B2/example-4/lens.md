# Zoom lens, 8 elements, 6.62 to 31.84 mm, f/3.94 to 6

- lens: US7576927B2/example-4
- source: US7576927B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 31.84
- f_number: 3.94 to 6
- half_field_deg: 31.495 to 6.855
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.62 to
31.84 mm at f/3.94 to 6. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.94 | 31.495 | 0.66 | 15.44 | 4.14 | 4.04 |
| 2 | 14.24 | 5.07 | 14.795 | 5.57 | 8.02 | 8.61 | 5.47 |
| 3 | 31.84 | 6 | 6.855 | 11.58 | 1.75 | 13.26 | 7.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.742 | 3.35 | 1.497 / 81.54 | element 1, asphere |
| 2 | -47.3 | d2 | air | asphere |
| 3 | -21.35 | 0.78 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 6.062 | 1.48 | air | asphere |
| 5 | 8.57 | 1.72 | 1.92286 / 18.9 | element 3 |
| 6 | 14.739 | d6 | air |  |
| 7 | infinity | -0.21 | air | stop |
| 8 | 6.141 | 1.43 | 1.6935 / 53.21 | element 4, asphere |
| 9 | -22.532 | 0.62 | air |  |
| 10 | 8.223 | 1.77 | 1.64943 / 52.85 | element 5 |
| 11 | 27.848 | 0.01 | 1.56384 / 60.67 | element 6 |
| 12 | 27.848 | 0.5 | 1.93936 / 23.89 | element 7 |
| 13 | 4.049 | d13 | air |  |
| 14 | 15.568 | 2.11 | 1.71575 / 41.26 | element 8 |
| 15 | -46.256 | d15 | air |  |
| 16 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.57 | air |  |
| 18 | infinity | 0.47 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.897 | -1.34975E-05 | 6.72501E-07 | -5.17799E-09 | 1.54082E-10 |
| 2 | -5.646 | 1.91043E-06 | 1.45719E-06 | -2.03335E-08 | 2.99184E-10 |
| 3 | -2.963 | 4.02597E-04 | -6.27977E-06 | -4.44357E-09 | 7.81851E-10 |
| 4 | -0.617 | 4.29831E-04 | 1.14997E-05 | -1.28838E-07 | -1.00872E-08 |
| 8 | -0.396 | -5.00977E-04 | 9.08503E-06 | -1.75461E-06 | 9.60499E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14.24 | mm | 0.057 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 31.84 | mm | 0.127 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
