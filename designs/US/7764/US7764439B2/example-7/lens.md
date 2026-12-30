# Zoom lens, 9 elements, 6.58 to 31.99 mm, f/2.72 to 4.85

- lens: US7764439B2/example-7
- source: US7764439B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.58 to 31.99
- f_number: 2.72 to 4.85
- half_field_deg: 32.62 to 6.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.58 to 31.99 mm at
f/2.72 to 4.85, with a half field of 32.62 to 6.55 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.58 | 2.72 | 32.625 | 1.05 | 10.16 | 2.8 | 1.74 |
| 2 | 10.2 | 3.02 | 20.17 | 4.58 | 5.92 | 2.06 | 3.64 |
| 3 | 16.4 | 3.47 | 12.62 | 8.85 | 3.32 | 3.71 | 3.89 |
| 4 | 22.69 | 3.96 | 9.24 | 11.09 | 1.97 | 6.49 | 3.03 |
| 5 | 31.99 | 4.85 | 6.55 | 12.28 | 0.7 | 10.81 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.095 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 13.518 | 3.4 | 1.497 / 81.54 | element 2 |
| 3 | -101.177 | d3 | air |  |
| 4 | -16.982 | 1 | 1.8061 / 40.92 | element 3, asphere |
| 5 | 4.929 | 1.27 | air | asphere |
| 6 | 8.068 | 1.8 | 1.92286 / 20.88 | element 4 |
| 7 | 21.452 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.501 | 2.2 | 1.51633 / 64.14 | element 5, asphere |
| 10 | -9.014 | 0.5 | 1.7552 / 27.51 | element 6 |
| 11 | -292.165 | 0.1 | air |  |
| 12 | 5.626 | 1.54 | 1.64 / 60.08 | element 7 |
| 13 | -89.546 | 1.28 | air | asphere |
| 14 | -20.73 | 0.8 | 1.762 / 40.1 | element 8, asphere |
| 15 | 4.852 | d15 | air | asphere |
| 16 | 10.169 | 1.8 | 1.51823 / 58.9 | element 9 |
| 17 | 189.133 | d17 | air | asphere |
| 18 | infinity | 0.53 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.946 | 4.84159E-05 | 9.45464E-06 | -4.44388E-07 | 6.75559E-09 |
| 5 | 0 | -6.13111E-04 | -1.65534E-05 | 8.4286E-08 | -7.94179E-08 |
| 9 | 0 | -2.91618E-04 | -2.8173E-05 | 2.58747E-07 | -1.14929E-07 |
| 13 | 0 | 4.46072E-04 | -5.02786E-05 | -1.55359E-05 | 7.63152E-07 |
| 14 | -40.532 | -5.23184E-03 | -5.37771E-04 | -7.03569E-05 | 1.5276E-05 |
| 15 | 0 | -8.21368E-05 | -3.72623E-04 | 4.36786E-06 | 6.53299E-06 |
| 17 | 0 | -5.92248E-04 | 2.07817E-05 | -1.00456E-06 | 1.94084E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.58 | mm | 0.0263 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 10.2 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 16.4 | mm | 0.0656 | printed | lens table of Example 7 in text.md |
| f_4 | focal length | position 4 | 22.69 | mm | 0.0908 | printed | lens table of Example 7 in text.md |
| f_5 | focal length | position 5 | 31.99 | mm | 0.128 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
