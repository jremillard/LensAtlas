# Zoom lens, 18 elements, 12.232 to 100.53 mm, f/4.08

- lens: US10690895B2/example-5
- source: US10690895B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.232 to 100.53
- f_number: 4.08
- half_field_deg: 42.25 to 5.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 18 elements and 6 aspheric surfaces. The focal length is 12.232 to 100.53 mm at
f/4.08, with a half field of 42.25 to 5.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d15 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.232 | 4.08 | 42.25 | 0.6 | 30.55 | 10 | 1.7 | 5.825 |
| 2 | 34.291 | not given | 17 | 21.709 | 8.755 | 4.7 | 10.085 | 9.984 |
| 3 | 100.53 | 4.08 | 5.95 | 52.56 | 1 | 1.5 | 16.19 | 13.124 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.528 | 2.1 | 1.90366 / 31.32 | element 1 |
| 2 | 66.407 | 7.069 | 1.497 / 81.54 | element 2 |
| 3 | -1175.958 | 0.15 | air |  |
| 4 | 55.99 | 5.41 | 1.497 / 81.54 | element 3 |
| 5 | 218.62 | d5 | air |  |
| 6 | 547.313 | 1.5 | 1.8061 / 40.88 | element 4, asphere |
| 7 | 14.637 | 6.141 | air | asphere |
| 8 | -47.513 | 1.1 | 1.883 / 40.76 | element 5 |
| 9 | 31.696 | 0 | air |  |
| 10 | 31.696 | 3.987 | 1.72825 / 28.46 | element 6 |
| 11 | -44.962 | 2.095 | air |  |
| 12 | -16.749 | 1 | 1.497 / 81.54 | element 7 |
| 13 | 55.628 | 2.688 | 1.91082 / 35.25 | element 8 |
| 14 | -63.523 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 23.283 | 3.762 | 1.58313 / 59.38 | element 9, asphere |
| 17 | -467.386 | 1.736 | air | asphere |
| 18 | 32.536 | 4.58 | 1.497 / 81.54 | element 10 |
| 19 | -40.128 | 0.157 | air |  |
| 20 | 89.775 | 1 | 1.883 / 40.76 | element 11 |
| 21 | 14.365 | 3.13 | 1.497 / 81.54 | element 12 |
| 22 | 30.877 | 1.2 | air |  |
| 23 | 24.456 | 0.9 | 1.85478 / 24.8 | element 13 |
| 24 | 16.41 | 5.2 | 1.58313 / 59.38 | element 14 |
| 25 | -45.111 | d25 | air | asphere |
| 26 | 871.626 | 0.9 | 1.72 / 41.98 | element 15 |
| 27 | 10.464 | 3.338 | 1.8081 / 22.76 | element 16 |
| 28 | 15.385 | d28 | air |  |
| 29 | 35.348 | 10.327 | 1.497 / 81.54 | element 17, asphere |
| 30 | -16.421 | 1.3 | 1.90366 / 31.32 | element 18 |
| 31 | -25.684 | 15.233 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.8364E-06 | 1.6908E-07 | -1.0182E-09 | 2.9041E-12 | -3.3911E-15 |
| 7 | 0 | -2.209E-05 | 2.2977E-07 | -9.9659E-10 | 9.5578E-12 | -4.0453E-14 |
| 16 | 0 | -1.1596E-05 | -1.4295E-07 | 1.2772E-09 | -1.4071E-11 | 0 |
| 17 | 0 | 1.8764E-05 | -1.4606E-07 | 1.2128E-09 | -1.3563E-11 | 0 |
| 25 | 0 | 8.8921E-06 | 8.7418E-09 | -3.1606E-10 | 6.3295E-12 | -3.882E-14 |
| 29 | 0 | 5.3025E-06 | 3.9054E-08 | -4.7497E-12 | -1.9075E-13 | 7.9584E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.232 | mm | 0.0489 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 34.291 | mm | 0.137 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 100.53 | mm | 0.402 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
