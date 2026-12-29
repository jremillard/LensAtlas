# Zoom lens, 6 elements, 28.17 to 90.19 mm, f/3.64 to 9

- lens: US5691851A/example-58
- source: US5691851A
- example: Example 58, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.17 to 90.19
- f_number: 3.64 to 9
- half_field_deg: 38 to 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 5 aspheric
surfaces. The focal length is 28.17 to 90.19 mm at f/3.64 to 9, with a half field of 38 to 13.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.17 | 3.64 | 38 | 6.71 | 3.06 | 2.6 | 1.33 | 15.92 | 6.391096 |
| 2 | 52.6 | not given | not given | 4.51 | 14.08 | 6.37 | 4.63 | 3.66 | 38.808095 |
| 3 | 90.19 | 9 | 13.5 | 1.51 | 0.81 | 7.65 | 10.58 | 2.15 | 62.045486 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 690.43 | 1.3 | 1.49699 / 81.6 | element 1 |
| 2 | 26.19 | d2 | air | asphere |
| 3 | 20.65 | 2.3 | 1.77249 / 49.6 | element 2 |
| 4 | 23.31 | d4 | air |  |
| 5 | 14.34 | 2.5 | 1.618 / 63.4 | element 3, asphere |
| 6 | 68.41 | d6 | air |  |
| 7 | infinity | 0.99 | air | stop |
| 8 | -25.73 | 2.8 | 1.84665 | element 4, asphere |
| 9 | -161.4 | d9 | air |  |
| 10 | 1328.46 | 4.5 | 1.77249 / 49.6 | element 5 |
| 11 | -16.85 | d11 | air | asphere |
| 12 | -14.43 | 1.8 | 1.6097 / 57.8 | element 6, asphere |
| 13 | -102.98 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.05789 | 6.189E-06 | 8.33E-09 | 6.659E-11 |
| 5 | 0.219 | 1.507E-06 | 3.397E-07 | -8.543E-09 |
| 8 | 13.23 | 2.082E-05 | -8.274E-07 | 8.719E-08 |
| 11 | -2.612 | -4.988E-05 | -1.792E-08 | -1.183E-10 |
| 12 | -0.2825 | 3.173E-05 | -1.666E-07 | 3.858E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.17 | mm | 0.113 | printed | lens table of Example 58 in text.md |
| f_2 | focal length | position 2 | 52.6 | mm | 0.21 | printed | lens table of Example 58 in text.md |
| f_3 | focal length | position 3 | 90.19 | mm | 0.361 | printed | lens table of Example 58 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
