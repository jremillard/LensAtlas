# Zoom lens, 9 elements, 1 to 12.17 mm, f/1.85 to 2.8

- lens: US5739961A/example-24
- source: US5739961A
- example: Example 24, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.17
- f_number: 1.85 to 2.8
- half_field_deg: 34.4 to 3.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 12.17 mm at f/1.85 to 2.8, with a half field of 34.4 to 3.23
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.4 | 0.17 | 4.64 | 2.15 | 0.947228 |
| 2 | 5.61 | not given | not given | 3.34 | 0.63 | 1.22 | 2.726264 |
| 3 | 12.17 | 2.8 | 3.225 | 4.7 | 0.25 | 1.91 | 1.060407 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.022 | 0.258 | 1.84666 / 23.8 | element 1 |
| 2 | 6.247 | 0.244 | air |  |
| 3 | 9.486 | 0.778 | 1.72 / 50.3 | element 2 |
| 4 | -28.725 | 0.045 | air |  |
| 5 | 4.78 | 0.813 | 1.72 / 50.3 | element 3 |
| 6 | 58.542 | d6 | air |  |
| 7 | 8.186 | 0.172 | 1.7725 / 49.6 | element 4 |
| 8 | 1.531 | 0.655 | air |  |
| 9 | -3.51 | 0.151 | 1.72 / 50.3 | element 5 |
| 10 | 1.875 | 0.215 | air |  |
| 11 | 2.366 | 0.517 | 1.84666 / 23.8 | element 6 |
| 12 | 11.903 | d12 | air |  |
| 13 | infinity | 0.323 | air | stop |
| 14 | 5.38 | 0.754 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -4.924 | d15 | air |  |
| 16 | 3.057 | 0.172 | 1.84666 / 23.8 | element 8, asphere |
| 17 | 1.652 | 0.043 | air |  |
| 18 | 1.708 | 0.819 | 1.48749 / 70.2 | element 9 |
| 19 | -3.154 | 1.078 | air |  |
| 20 | infinity | 1.078 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.1333 | -7.818E-03 | -3.252E-04 | -2.543E-04 | 1.55E-04 |
| 16 | 0.0000001076 | 9.692E-05 | 4.234E-06 | 3.408E-05 | -6.216E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 24 in text.md |
| f_2 | focal length | position 2 | 5.61 | mm | 0.0224 | printed | lens table of Example 24 in text.md |
| f_3 | focal length | position 3 | 12.17 | mm | 0.0487 | printed | lens table of Example 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
