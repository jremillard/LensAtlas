# Zoom lens, 8 elements, 6.61 to 31.69 mm, f/3.74 to 5.76

- lens: US8049970B2/example-3
- source: US8049970B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.61 to 31.69
- f_number: 3.74 to 5.76
- half_field_deg: 31.245 to 6.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olmpus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.61 to
31.69 mm at f/3.74 to 5.76, with a half field of 31.245 to 6.78 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.61 | 3.74 | 31.245 | 1.15 | 11.78 | 5.01 | 3.35 |
| 2 | 14.33 | 4.96 | 14.7 | 7.09 | 6.32 | 10.35 | 2.88 |
| 3 | 31.69 | 5.76 | 6.78 | 13.79 | 1.55 | 13.81 | 3.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.267 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 12.871 | 0.32 | air |  |
| 3 | 13.474 | 2.99 | 1.6968 / 55.53 | element 2 |
| 4 | 200.326 | d4 | air |  |
| 5 | -25.331 | 1 | 1.80495 / 40.9 | element 3, asphere |
| 6 | 4.706 | 1.64 | air | asphere |
| 7 | 8.093 | 2.16 | 1.92286 / 18.9 | element 4 |
| 8 | 17.2 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.328 | 2.14 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -12.904 | 0.1 | air | asphere |
| 12 | 13.257 | 1.41 | 1.6968 / 55.53 | element 6 |
| 13 | -13.257 | 0.8 | 1.68893 / 31.07 | element 7 |
| 14 | 4.281 | d14 | air |  |
| 15 | 15.208 | 2.26 | 1.52542 / 55.78 | element 8, asphere |
| 16 | -29.575 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.089 | 6.9913E-04 | -2.66634E-05 | 5.4819E-07 | -4.25249E-09 |
| 6 | -0.296 | 1.7988E-04 | 1.54509E-05 | -3.56752E-06 | 7.97263E-08 |
| 10 | -0.166 | -4.2981E-04 | 2.9259E-05 | 4.3526E-06 | 4.57241E-07 |
| 11 | 0 | 1.01731E-03 | 2.95209E-05 | 1.04258E-05 | 3.52701E-07 |
| 15 | -1.49 | 5.63156E-05 | -7.43659E-06 | 7.17793E-07 | -1.89625E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 14.33 | mm | 0.0573 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 31.69 | mm | 0.127 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
