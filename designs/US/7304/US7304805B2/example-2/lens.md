# Zoom lens, 19 elements, 17.56 to 82.49 mm, f/4.1 to 5.8

- lens: US7304805B2/example-2
- source: US7304805B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.56 to 82.49
- f_number: 4.1 to 5.8
- half_field_deg: 37.9 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 19 elements and one aspheric surface. The focal length is 17.56 to 82.49
mm at f/4.1 to 5.8, with a half field of 37.9 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d15 | d21 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.56 | 4.1 | 37.9 | 1.89 | 14.88 | 2.78 | 1.6 | 9.28 | 38.999321 |
| 2 | 24.05 | not given | not given | 7.65 | 11.79 | 1.82 | 3.39 | 7.49 | 42.195822 |
| 3 | 82.49 | 5.8 | 9.4 | 29.68 | 1.5 | 2.67 | 9.15 | 1.73 | 51.216824 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.052 | 1.4 | 1.84666 / 23.9 | element 1 |
| 2 | 41.809 | 1.82 | 1.55324 / 39.8 | element 2 |
| 3 | 54.035 | 5.82 | 1.62299 / 58.2 | element 3 |
| 4 | 475.253 | 0.12 | air |  |
| 5 | 38.654 | 5.71 | 1.713 / 53.9 | element 4 |
| 6 | 121.921 | d6 | air |  |
| 7 | 94.474 | 1.2 | 1.7725 / 49.6 | element 5 |
| 8 | 9.872 | 5.2 | air |  |
| 9 | -133.983 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 24.224 | 0.15 | air |  |
| 11 | 15.495 | 3.86 | 1.80518 / 25.4 | element 7 |
| 12 | -66.847 | 0.23 | air |  |
| 13 | -46.913 | 1 | 1.67003 / 47.2 | element 8 |
| 14 | 34.072 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 73.554 | 0.8 | 1.713 / 53.9 | element 9 |
| 17 | 12.985 | 3.48 | 1.48749 / 70.2 | element 10 |
| 18 | -39.745 | 0.15 | air |  |
| 19 | 21.854 | 4.81 | 1.48749 / 70.2 | element 11 |
| 20 | -12.728 | 0.9 | 1.69895 / 30.1 | element 12 |
| 21 | -18.228 | d21 | air |  |
| 22 | -66.696 | 3.59 | 1.80518 / 25.4 | element 13 |
| 23 | -17.045 | 0.8 | 1.744 / 44.8 | element 14 |
| 24 | 74.452 | 1.4 | air |  |
| 25 | -18.452 | 1.2 | 1.60311 / 60.6 | element 15 |
| 26 | -36.139 | d26 | air |  |
| 27 | 93.46 | 5.63 | 1.58313 / 59.4 | element 16 |
| 28 | -21.965 | 0.22 | air | asphere |
| 29 | -113.18 | 6.54 | 1.48749 / 70.2 | element 17 |
| 30 | -24.445 | 2 | 1.55324 / 39.8 | element 18 |
| 31 | -14.863 | 1.3 | 1.84666 / 23.9 | element 19 |
| 32 | -36.128 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 28 | -0.254953 | 4.989677E-06 | 3.273619E-09 | 1.796941E-11 | -4.812577E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.56 | mm | 0.0702 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 24.05 | mm | 0.0962 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 82.49 | mm | 0.33 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
