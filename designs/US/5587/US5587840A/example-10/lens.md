# Zoom lens, 7 elements, 29.09 to 109.41 mm, f/5.7 to 9.5

- lens: US5587840A/example-10
- source: US5587840A
- example: Example 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.09 to 109.41
- f_number: 5.7 to 9.5
- half_field_deg: 36.65 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 29.09 to 109.41 mm at f/5.7 to 9.5, with a half field of 36.65 to 11.2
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

| position | focal length | F-number | half field (deg) | d4 | d6 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.09 | 5.7 | 36.65 | 0.5 | 3.24 | 2.91 | 11.96 | 5.836381 |
| 2 | 58.3 | not given | not given | 7.88 | 6.03 | 8.74 | 6.13 | 23.613655 |
| 3 | 109.41 | 9.5 | 11.2 | 17.66 | 10.06 | 12.34 | 2.53 | 50.221588 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.669 | 3.31 | 1.48749 / 70.2 | element 1 |
| 2 | -39.863 | 0.16 | air |  |
| 3 | -37.259 | 1.2 | 1.846659 / 23.8 | element 2 |
| 4 | -111.494 | d4 | air |  |
| 5 | 16.244 | 2.56 | 1.728249 / 28.5 | element 3 |
| 6 | 23.259 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -10.568 | 1 | 1.834 / 37.2 | element 4 |
| 9 | -19.878 | 0.15 | air |  |
| 10 | 39.18 | 3.51 | 1.48749 / 70.2 | element 5 |
| 11 | -16.607 | 0.13 | air |  |
| 12 | -115.296 | 3.76 | 1.583126 / 59.4 | element 6 |
| 13 | -15.25 | d13 | air | asphere |
| 14 | -10.597 | 2.01 | 1.66532 / 55.4 | element 7, asphere |
| 15 | -607.286 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -3.65112 | -5.47628E-05 | 1.29847E-06 | -9.17269E-09 | 4.43356E-12 |
| 14 | -0.572769 | 8.491E-05 | 7.24403E-07 | -7.58132E-09 | 2.20266E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.09 | mm | 0.116 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 58.3 | mm | 0.233 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 109.41 | mm | 0.438 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
