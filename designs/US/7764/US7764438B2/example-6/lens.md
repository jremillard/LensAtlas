# Zoom lens, 7 elements, 6.72 to 32.89 mm, f/3.14 to 5

- lens: US7764438B2/example-6
- source: US7764438B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.72 to 32.89
- f_number: 3.14 to 5
- half_field_deg: 33.8 to 6.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 7 elements and 7 aspheric surfaces. The focal length is 6.72 to 32.89 mm at
f/3.14 to 5, with a half field of 33.8 to 6.53 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.72 | 3.14 | 33.8 | 1.133 | 9.311 | 4.834 | 4.397 |
| 2 | 10.1 | 3.37 | 20.82 | 3.735 | 6.465 | 4.269 | 6.25 |
| 3 | 14.8 | 3.63 | 14.01 | 6.231 | 4.763 | 5.753 | 6.24 |
| 4 | 22.14 | 4.19 | 9.56 | 7.193 | 2.069 | 6.268 | 9.045 |
| 5 | 32.89 | 5 | 6.53 | 8.581 | 0.9 | 13.689 | 6.106 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -98.083 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 28.999 | 0.2 | air |  |
| 3 | 13.871 | 4 | 1.7432 / 49.34 | element 2, asphere |
| 4 | -18.782 | d4 | air | asphere |
| 5 | -8.08 | 0.9 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 5.187 | 0.946 | air | asphere |
| 7 | 7.496 | 1.7 | 1.92286 / 18.9 | element 4 |
| 8 | 15.803 | d8 | air |  |
| 9 | infinity | 0.303 | air | stop |
| 10 | 4.751 | 4.174 | 1.72916 / 54.68 | element 5 |
| 11 | -13.632 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 13.028 | d12 | air | asphere |
| 13 | 58.675 | 1.9 | 1.7432 / 49.34 | element 7, asphere |
| 14 | -31.793 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.251 | 1.61518E-05 | -2.76258E-06 | 5.76931E-08 | -4.7076E-10 | 0 |
| 4 | -8.53 | 2.03188E-05 | -2.21974E-06 | 6.85474E-08 | -6.52439E-10 | 0 |
| 5 | -10.198 | -1.31225E-04 | -4.01517E-05 | 4.65102E-06 | -2.38759E-07 | 4.64521E-09 |
| 6 | -1.32 | 2.197E-03 | -1.54581E-04 | 1.3534E-05 | -9.33151E-07 | 2.68339E-08 |
| 12 | -4.136 | 3.18369E-03 | 3.13607E-04 | -5.48068E-05 | 1.02777E-05 | 0 |
| 13 | -1978.115 | 1.07093E-04 | -1.07574E-04 | 7.45454E-06 | -3.42745E-07 | 0 |
| 14 | -18.018 | -8.05881E-04 | -8.41325E-06 | -1.49187E-07 | -5.14667E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.72 | mm | 0.0269 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 10.1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 14.8 | mm | 0.0592 | printed | lens table of Example 6 in text.md |
| f_4 | focal length | position 4 | 22.14 | mm | 0.0886 | printed | lens table of Example 6 in text.md |
| f_5 | focal length | position 5 | 32.89 | mm | 0.132 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
