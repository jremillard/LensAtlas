# Zoom lens, 8 elements, 4.31 to 11.07 mm, f/2.8 to 4.6

- lens: US6191896B1/example-7
- source: US6191896B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.31 to 11.07
- f_number: 2.8 to 4.6
- half_field_deg: 36.6 to 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 8 elements and one aspheric surface. The focal length is 4.31 to 11.07 mm at f/2.8 to
4.6, with a half field of 36.6 to 16.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.31 | 2.8 | 36.6 | 1.73 | 8.97 | 0.7 | 2.2 | 0.8 | 2.105582 |
| 2 | 7.45 | not given | not given | 4.77 | 2.71 | 1.74 | 1.16 | 4.02 | 1.983993 |
| 3 | 11.07 | 4.6 | 16.1 | 3.93 | 0.8 | 2.7 | 0.2 | 6.77 | 1.928978 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.162 | 1 | 1.525479 / 66.1 | element 1 |
| 2 | 6.88 | d2 | air |  |
| 3 | 18.453 | 1 | 1.697 / 55.5 | element 2 |
| 4 | 4.373 | 1.24 | air |  |
| 5 | 8.151 | 1.45 | 1.847 / 23.8 | element 3, asphere |
| 6 | 9.729 | d6 | air |  |
| 7 | 15.609 | 1.47 | 1.49367 / 69.6 | element 4 |
| 8 | -9.984 | 0.2 | air |  |
| 9 | 4.988 | 1.46 | 1.500343 / 68.8 | element 5 |
| 10 | 30.44 | 0.7 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -16.597 | 1 | 1.830259 / 26.8 | element 6 |
| 13 | 14.364 | d13 | air |  |
| 14 | 8.591 | 1.49 | 1.583126 / 59.4 | element 7 |
| 15 | -9.222 | 0.84 | air | asphere |
| 16 | -4.325 | 1.18 | 1.847 / 23.8 | element 8 |
| 17 | -5.692 | d17 | air |  |
| 18 | infinity | 3 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 4.67167E-04 | 4.28221E-05 | -2.21266E-06 | 1.51236E-07 |
| 15 | 0 | 1.45364E-03 | -1.39989E-05 | 4.64898E-06 | -4.92888E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.31 | mm | 0.0172 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 7.45 | mm | 0.0298 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 11.07 | mm | 0.0443 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  5: A4, A6, A8, A10).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
