# Zoom lens, 7 elements, 5.8 to 16.24 mm, f/2.84 to 4.93

- lens: US6833964B2/example-3
- source: US6833964B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 16.24
- f_number: 2.84 to 4.93
- half_field_deg: 32.8 to 11.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 5.8 to 16.24 mm at f/2.84 to 4.93, with a half field of 32.8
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
| 1 | 5.8 | 2.84 | 32.8 | 15.432 | 4.358 | 2.514007 |
| 2 | 10.44 | not given | not given | 6.06 | 8.885 | 2.513769 |
| 3 | 16.24 | 4.93 | 11.85 | 1.876 | 14.543 | 2.513778 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.083 | 1 | 1.8044 / 39.59 | element 1 |
| 2 | 9.8417 | 1.8042 | air |  |
| 3 | 1857.5031 | 1 | 1.51823 / 58.96 | element 2 |
| 4 | 8.5385 | 1.1676 | air |  |
| 5 | 9.789 | 2.0846 | 1.80518 / 25.43 | element 3 |
| 6 | 20.6297 | d6 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 11.2714 | 1.63 | 1.58313 / 59.62 | element 4, asphere |
| 9 | -22.6904 | 0.1 | air |  |
| 10 | 7.6838 | 2.218 | 1.788 / 47.38 | element 5 |
| 11 | -7.0146 | 1.666 | 1.6727 / 32.11 | element 6 |
| 12 | 3.929 | d12 | air |  |
| 13 | 109.4427 | 2.3 | 1.58313 / 59.62 | element 7, asphere |
| 14 | -8.9226 | 0.1 | air |  |
| 15 | infinity | 2.17 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -2.8821 | -6.8466E-05 | -2.6229E-05 | 3.0039E-06 | -1.7573E-07 |
| 13 | 74.3961 | -7.2331E-04 | -1.9771E-05 | -1.0473E-06 | 2.4613E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 10.44 | mm | 0.0418 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 16.24 | mm | 0.065 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
