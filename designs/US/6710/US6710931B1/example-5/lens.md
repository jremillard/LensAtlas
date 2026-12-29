# Zoom projection lens, 10 elements, 28.9 to 86.89 mm, f/4 to 5.88

- lens: US6710931B1/example-5
- source: US6710931B1
- example: Example 5, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 86.89
- f_number: 4 to 5.88
- half_field_deg: 36.8 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens, and image pickup
apparatus and image projection apparatus using the same". It has 10 elements and one aspheric
surface. The focal length is 28.9 to 86.89 mm at f/4 to 5.88, with a half field of 36.8 to 14
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 4 | 36.8 | 38.01 | 1.55 | 12.71 | 38.655237 |
| 2 | 50.59 | not given | not given | 13.73 | 7.2 | 7.06 | 13.3 |
| 3 | 86.89 | 5.88 | 14 | 1.09 | 13.24 | 1.02 | 36.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.198 | 1.8 | 1.72342 / 38 | element 1 |
| 2 | 18.688 | 9.91 | air |  |
| 3 | -75.702 | 1.6 | 1.622992 / 58.2 | element 2 |
| 4 | 42.141 | 0.9 | air |  |
| 5 | 31.598 | 2.97 | 1.84666 / 23.8 | element 3 |
| 6 | 71.86 | d6 | air |  |
| 7 | 43.415 | 2.3 | 1.658441 / 50.9 | element 4 |
| 8 | -241.234 | 0.1 | air |  |
| 9 | 27.19 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 15.034 | 5.65 | 1.570989 / 50.8 | element 6 |
| 11 | -97.682 | d11 | air |  |
| 12 | infinity | 1.77 | air | stop |
| 13 | -74.227 | 0.8 | 1.688931 / 31.1 | element 7 |
| 14 | 14.23 | 2.47 | 1.805181 / 25.4 | element 8 |
| 15 | 58.52 | d15 | air |  |
| 16 | 3775.366 | 1 | 1.58306 / 30.2 | element 9 |
| 17 | 54.758 | 1.13 | air | asphere |
| 18 | -120.938 | 2.3 | 1.51633 / 64.1 | element 10 |
| 19 | -26.355 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 2.14995E-05 | -1.88071E-08 | 6.82596E-10 | -4.81611E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 50.59 | mm | 0.202 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 86.89 | mm | 0.348 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
