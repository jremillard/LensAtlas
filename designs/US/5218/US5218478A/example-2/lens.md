# Zoom lens, 4 elements, 39.29 to 57.99 mm, f/6.1 to 9

- lens: US5218478A/example-2
- source: US5218478A
- example: Example 2, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.29 to 57.99
- f_number: 6.1 to 9
- half_field_deg: 28.8 to 20.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized zoom lens". It has 4 elements and
one aspheric surface. The focal length is 39.29 to 57.99 mm at f/6.1 to 9, with a half field of 28.8
to 20.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 39.29 | 6.1 | 28.8 | 17.94 | 10.391491 |
| 2 | 49.11 | not given | not given | 10.49 | 23.527888 |
| 3 | 57.99 | 9 | 20.4 | 5.92 | 35.42272 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.65 | 1.2 | 1.58376 / 30.2 | element 1, asphere |
| 2 | 19.43 | 10.94 | air |  |
| 3 | 45.42 | 3 | 1.48749 / 70.2 | element 2 |
| 4 | -17.09 | 3.95 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -115.95 | 3 | 1.56384 / 60.7 | element 3 |
| 7 | -22.63 | 3.91 | air |  |
| 8 | -16.38 | 2 | 1.70154 / 41.2 | element 4 |
| 9 | 219.48 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.94E-05 | -3.17E-07 | 3.84E-09 | -3.69E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.29 | mm | 0.157 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 49.11 | mm | 0.196 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 57.99 | mm | 0.232 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints two coefficients C. The second, 3.84E-09, stands in the place of D and is taken
  as the r^8 term.
