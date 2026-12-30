# Zoom lens, 8 elements, 6.61 to 31.75 mm, f/3.41 to 4.93

- lens: US7764438B2/example-4
- source: US7764438B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.61 to 31.75
- f_number: 3.41 to 4.93
- half_field_deg: 31.59 to 6.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 7 aspheric surfaces. The focal length is 6.61 to 31.75 mm at
f/3.41 to 4.93, with a half field of 31.59 to 6.9 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.61 | 3.41 | 31.585 | 0.788 | 9.864 | 2.354 | 4.257 |
| 2 | 10.13 | 4.29 | 21.45 | 2.232 | 7.392 | 7.289 | 3.532 |
| 3 | 17.14 | 4.56 | 12.77 | 6.973 | 4.459 | 8.263 | 4.215 |
| 4 | 23.2 | 4.64 | 9.51 | 9.211 | 2.556 | 8.516 | 4.56 |
| 5 | 31.75 | 4.93 | 6.9 | 11.312 | 1.5 | 10.559 | 2.497 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.844 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 12.784 | 0.102 | air |  |
| 3 | 12.17 | 3.35 | 1.58913 / 61.28 | element 2, asphere |
| 4 | -80.304 | d4 | air | asphere |
| 5 | -21.251 | 0.8 | 1.8061 / 40.88 | element 3, asphere |
| 6 | 4.237 | 1.128 | air | asphere |
| 7 | 6.732 | 1.8 | 1.92286 / 18.9 | element 4 |
| 8 | 13.803 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.271 | 1.9 | 1.58313 / 59.46 | element 5, asphere |
| 11 | -12.812 | 0.162 | air | asphere |
| 12 | 17.207 | 1.7 | 1.816 / 46.62 | element 6 |
| 13 | -5.54 | 0.7 | 1.6668 / 33.05 | element 7 |
| 14 | 3.652 | 0.8 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 16.176 | 2.2 | 1.58913 / 61.28 | element 8, asphere |
| 17 | -21.83 | d17 | air |  |
| 18 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.30559E-06 | -1.00105E-08 | 0 | 0 |
| 4 | 0 | 2.5674E-05 | -3.85836E-08 | -5.49885E-10 | 1.58584E-11 |
| 5 | 0 | 9.26214E-05 | 1.46075E-05 | -5.55617E-07 | 7.56943E-09 |
| 6 | -0.506 | -2.89325E-04 | 2.96203E-05 | -7.14232E-07 | 1.38028E-08 |
| 10 | 0.173 | -1.32851E-03 | 2.46293E-05 | -3.40819E-06 | 7.87783E-08 |
| 11 | 0 | 7.76003E-04 | 3.28829E-05 | 0 | 0 |
| 16 | 2.34 | 1.21657E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 10.13 | mm | 0.0405 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 17.14 | mm | 0.0686 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 23.2 | mm | 0.0928 | printed | lens table of Example 4 in text.md |
| f_5 | focal length | position 5 | 31.75 | mm | 0.127 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
