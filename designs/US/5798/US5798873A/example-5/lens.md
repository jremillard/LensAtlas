# Zoom lens, 6 elements, 39.1 to 58 mm, f/4.66 to 6.91

- lens: US5798873A/example-5
- source: US5798873A
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 58
- f_number: 4.66 to 6.91
- half_field_deg: 28.95 to 20.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized zoom lens". It has 6 elements and
one aspheric surface. The focal length is 39.1 to 58 mm at f/4.66 to 6.91, with a half field of
28.95 to 20.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.1 | 4.66 | 28.95 | 7.58 | 13.068415 |
| 2 | 45.03 | not given | not given | 5.71 | 18.607941 |
| 3 | 58 | 6.91 | 20.45 | 2.94 | 30.786454 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.24 | 1.9 | 1.57098 / 50.8 | element 1 |
| 2 | 262.2 | 0.73 | air |  |
| 3 | -17.3 | 1.2 | 1.834 / 37.2 | element 2 |
| 4 | 25.06 | 1.13 | air |  |
| 5 | 181.14 | 4.09 | 1.51633 / 64.2 | element 3 |
| 6 | -14.31 | 0.15 | air |  |
| 7 | 74.58 | 2.15 | 1.58312 / 59.4 | element 4 |
| 8 | -22.6 | 1.3 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -30.93 | 1.8 | 1.58306 / 30.2 | element 5, asphere |
| 11 | -25.21 | 6.39 | air |  |
| 12 | -11.19 | 1.2 | 1.69679 / 55.5 | element 6 |
| 13 | -54.85 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 3.441E-05 | 5.133E-07 | -6.64E-09 | 7.402E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 45.03 | mm | 0.18 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 58 | mm | 0.232 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
