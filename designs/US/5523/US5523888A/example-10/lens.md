# Zoom lens, 12 elements, 28.84 to 101.06 mm, f/4.3 to 9

- lens: US5523888A/example-10
- source: US5523888A
- example: Example 10, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 101.06
- f_number: 4.3 to 9
- half_field_deg: 36.9 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 28.84 to 101.06 mm at f/4.3 to 9, with a half field of 36.9 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.3 | 36.9 | 11.13 | 1.75 | 7.81 | 7.326565 |
| 2 | 53.99 | not given | not given | 7.64 | 5.63 | 3.02 | 24.575692 |
| 3 | 101.06 | 9 | 12.1 | 0.78 | 8.5 | 0.72 | 51.046114 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1498.59 | 2.6 | 1.51741 / 52.4 | element 1 |
| 2 | -54.39 | 0.93 | air |  |
| 3 | -33.62 | 1.2 | 1.77249 / 49.6 | element 2 |
| 4 | 27.91 | 2.8 | 1.84665 / 23.8 | element 3 |
| 5 | 234.39 | d5 | air |  |
| 6 | 19.03 | 1 | 1.84665 / 23.8 | element 4 |
| 7 | 13.96 | 4 | 1.48749 / 70.2 | element 5 |
| 8 | -20.86 | 1 | 1.84665 / 23.8 | element 6 |
| 9 | -27.47 | d9 | air |  |
| 10 | infinity | 2.67 | air | stop |
| 11 | -24.77 | 1.19 | 1.80518 / 25.4 | element 7, asphere |
| 12 | -48.25 | 0.36 | air |  |
| 13 | -37.57 | 6.88 | 1.6779 / 55.3 | element 8 |
| 14 | -12.32 | 0.3 | air |  |
| 15 | -19.26 | 2.5 | 1.58312 / 59.4 | element 9, asphere |
| 16 | -16.21 | d16 | air |  |
| 17 | -32.86 | 3 | 1.76181 / 26.6 | element 10 |
| 18 | -17.84 | 0.2 | air |  |
| 19 | -25.77 | 1.3 | 1.69679 / 55.5 | element 11 |
| 20 | -259.59 | 4.6 | air |  |
| 21 | -14.73 | 1.5 | 1.71299 / 53.8 | element 12 |
| 22 | 152.09 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 4.915 | -1.142E-04 | -8.696E-07 | -1E-08 |
| 15 | 1.178 | 2.221E-05 | 1.607E-07 | 9.896E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 53.99 | mm | 0.216 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 101.06 | mm | 0.404 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
