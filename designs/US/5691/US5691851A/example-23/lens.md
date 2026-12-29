# Zoom lens, 12 elements, 28.8 to 101.96 mm, f/4.3 to 9

- lens: US5691851A/example-23
- source: US5691851A
- example: Example 23, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.96
- f_number: 4.3 to 9
- half_field_deg: 36.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 28.8 to 101.96 mm at f/4.3 to 9, with a half field of 36.9 to 12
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

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.3 | 36.9 | 11.17 | 1 | 1.62 | 6.51 | 7.059794 |
| 2 | 54.19 | not given | not given | 7.84 | 4.57 | 1.28 | 2.36 | 24.016122 |
| 3 | 101.96 | 9 | 12 | 0.92 | 7.36 | 0.71 | 0.71 | 50.202517 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4116.96 | 2.6 | 1.51741 / 52.4 | element 1 |
| 2 | -51.61 | 0.88 | air |  |
| 3 | -32.32 | 1.2 | 1.77249 / 49.6 | element 2 |
| 4 | 28.95 | 2.8 | 1.84665 / 23.8 | element 3 |
| 5 | 265.48 | d5 | air |  |
| 6 | 18.85 | 1 | 1.84665 / 23.8 | element 4 |
| 7 | 13.87 | 4 | 1.48749 / 70.2 | element 5 |
| 8 | -21.28 | 1 | 1.84665 / 23.8 | element 6 |
| 9 | -27.55 | d9 | air |  |
| 10 | infinity | 3 | air | stop |
| 11 | -25.23 | 1.36 | 1.80518 / 25.4 | element 7, asphere |
| 12 | -47.39 | 0.14 | air |  |
| 13 | -36.1 | 6.85 | 1.6779 / 55.3 | element 8 |
| 14 | -12.22 | d14 | air |  |
| 15 | -19.48 | 2.5 | 1.58312 / 59.4 | element 9, asphere |
| 16 | -16.04 | d16 | air |  |
| 17 | -32.4 | 3 | 1.76181 / 26.6 | element 10 |
| 18 | -18.03 | 0.17 | air |  |
| 19 | -25.42 | 1.3 | 1.69679 / 55.5 | element 11 |
| 20 | -921.97 | 4.59 | air |  |
| 21 | -14.26 | 1.5 | 1.71299 / 53.8 | element 12 |
| 22 | 190.18 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 4.91 | -1.2E-04 | -6.48E-07 | -1.53E-08 |
| 15 | 1.19 | 2.27E-05 | 1.48E-07 | 1.04E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 23 in text.md |
| f_2 | focal length | position 2 | 54.19 | mm | 0.217 | printed | lens table of Example 23 in text.md |
| f_3 | focal length | position 3 | 101.96 | mm | 0.408 | printed | lens table of Example 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
