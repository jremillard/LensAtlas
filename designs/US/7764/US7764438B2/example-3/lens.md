# Zoom lens, 8 elements, 6.61 to 31.73 mm, f/3.26 to 5

- lens: US7764438B2/example-3
- source: US7764438B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.61 to 31.73
- f_number: 3.26 to 5
- half_field_deg: 31.52 to 6.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.61 to 31.73 mm at
f/3.26 to 5, with a half field of 31.52 to 6.83 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.61 | 3.26 | 31.52 | 0.77 | 9.942 | 3.15 | 3.797 |
| 2 | 10.13 | 3.97 | 20.985 | 2.506 | 6.944 | 6.765 | 3.703 |
| 3 | 16.15 | 4.37 | 13.205 | 6.816 | 4.495 | 8.635 | 4.116 |
| 4 | 21.92 | 4.62 | 9.785 | 9.646 | 3.38 | 10.09 | 3.5 |
| 5 | 31.73 | 5 | 6.83 | 12.167 | 1.62 | 11.932 | 2.621 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.078 | 1.1 | 1.92286 / 20.88 | element 1 |
| 2 | 14.113 | 3.15 | 1.58313 / 59.46 | element 2 |
| 3 | -58.921 | d3 | air | asphere |
| 4 | -18.603 | 0.9 | 1.8061 / 40.88 | element 3, asphere |
| 5 | 4.824 | 0.918 | air | asphere |
| 6 | 6.775 | 2 | 1.92286 / 18.9 | element 4 |
| 7 | 12.917 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 5.507 | 1.7 | 1.58313 / 59.46 | element 5, asphere |
| 10 | -8.65 | 0.1 | air | asphere |
| 11 | 18.628 | 1.9 | 1.834 / 37.16 | element 6 |
| 12 | -4.831 | 0.5 | 1.69895 / 30.13 | element 7 |
| 13 | 3.538 | 0.8 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 22.547 | 2.1 | 1.58313 / 59.46 | element 8, asphere |
| 16 | -14.889 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.95518E-05 | 3.57791E-08 | -1.67912E-09 | 1.69933E-11 |
| 4 | 0 | 2.67251E-04 | 3.47099E-06 | -1.96142E-07 | 2.74842E-09 |
| 5 | -2.442 | 2.15214E-03 | -9.21729E-06 | 1.17029E-07 | 1.59779E-08 |
| 9 | -3.649 | -3.50628E-05 | -1.35947E-04 | -1.65657E-05 | -3.41534E-06 |
| 10 | 0 | -6.78892E-04 | 1.04973E-06 | -4.11558E-05 | 0 |
| 15 | -20.528 | 2.62461E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 10.13 | mm | 0.0405 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 16.15 | mm | 0.0646 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 21.92 | mm | 0.0877 | printed | lens table of Example 3 in text.md |
| f_5 | focal length | position 5 | 31.73 | mm | 0.127 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.54 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.54 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.54 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.54 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 0.54 | mm | 0.03 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
