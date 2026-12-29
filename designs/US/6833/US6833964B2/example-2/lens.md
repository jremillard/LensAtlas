# Zoom lens, 7 elements, 5.8 to 16.24 mm, f/2.84 to 4.94

- lens: US6833964B2/example-2
- source: US6833964B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 16.24
- f_number: 2.84 to 4.94
- half_field_deg: 32.85 to 11.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 5.8 to 16.24 mm at f/2.84 to 4.94, with a half field of 32.85
to 11.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.84 | 32.85 | 15.519 | 4.111 | 2.51397 |
| 2 | 10.44 | not given | not given | 6.092 | 8.543 | 2.513766 |
| 3 | 16.24 | 4.94 | 11.85 | 1.883 | 14.083 | 2.51385 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.8416 | 1 | 1.8044 / 39.59 | element 1 |
| 2 | 10.7972 | 1.6011 | air |  |
| 3 | 879.053 | 1 | 1.51823 / 58.96 | element 2 |
| 4 | 8.4702 | 1.3481 | air |  |
| 5 | 9.9318 | 2.0681 | 1.80518 / 25.43 | element 3 |
| 6 | 21.0498 | d6 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 8.9099 | 1.7263 | 1.58313 / 59.62 | element 4, asphere |
| 9 | -22.9821 | 0.1 | air |  |
| 10 | 9.1096 | 2.1307 | 1.788 / 47.38 | element 5 |
| 11 | -6.9597 | 1.8562 | 1.6727 / 32.11 | element 6 |
| 12 | 3.9539 | d12 | air |  |
| 13 | -150.82 | 2.3 | 1.58313 / 59.62 | element 7, asphere |
| 14 | -7.8079 | 0.1 | air |  |
| 15 | infinity | 2.17 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -2.6093 | -1.8634E-05 | -6.6441E-06 | -4.9436E-07 | 4.3915E-08 |
| 13 | 53.8059 | -1.0402E-03 | 4.8931E-05 | -2.9191E-06 | 6.6651E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 10.44 | mm | 0.0418 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 16.24 | mm | 0.065 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
