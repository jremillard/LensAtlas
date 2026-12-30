# Zoom lens, 12 elements, 36.13 to 130.6 mm, f/3.6 to 8.1

- lens: US5289317A/example-3
- source: US5289317A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.13 to 130.6
- f_number: 3.6 to 8.1
- half_field_deg: 30.9 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements and
one aspheric surface. The focal length is 36.13 to 130.6 mm at f/3.6 to 8.1, with a half field of 30.9 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d18 | d24 |
|---|---|---|---|---|---|---|
| 1 | 36.13 | 3.6 | 30.9 | 22.69 | 8.82 | 13.418924 |
| 2 | 76.09 | not given | not given | 7.04 | 4.14 | 41.058923 |
| 3 | 130.6 | 8.1 | 9.4 | 1.16 | 1.16 | 78.8236 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.2 | 1.3 | 1.816 / 46.6 | element 1 |
| 2 | 32.04 | 3.7 | air |  |
| 3 | -183.91 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 32.19 | 0.15 | air |  |
| 5 | 19.7 | 3.6 | 1.58347 / 30.2 | element 3, asphere |
| 6 | 105.2 | d6 | air |  |
| 7 | 289.44 | 2.85 | 1.497 / 81.6 | element 4 |
| 8 | -31.11 | 0.16 | air |  |
| 9 | 27.68 | 3.06 | 1.48749 / 70.2 | element 5 |
| 10 | -122.87 | 1.02 | 1.84666 / 23.9 | element 6 |
| 11 | 153.05 | 0.15 | air |  |
| 12 | 13.13 | 2.7 | 1.60311 / 60.7 | element 7 |
| 13 | 26.31 | 3 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | -167.1 | 2.04 | 1.834 / 37.2 | element 8 |
| 16 | 14.07 | 1.22 | air |  |
| 17 | 26.97 | 2.6 | 1.62606 / 39.2 | element 9 |
| 18 | -33.53 | d18 | air |  |
| 19 | -28.69 | 2.7 | 1.5927 / 35.3 | element 10 |
| 20 | -16.21 | 3.7 | air |  |
| 21 | -15.48 | 1.2 | 1.6968 / 55.5 | element 11 |
| 22 | -26.35 | 1.34 | air |  |
| 23 | -16.62 | 1.2 | 1.6968 / 55.5 | element 12 |
| 24 | -39.59 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.96935E-05 | -4.2762E-08 | -2.11643E-11 | -1.02294E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.13 | mm | 0.145 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 76.09 | mm | 0.304 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 130.6 | mm | 0.522 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint: the zoom table prints the focal length of the first position as 33.13. The head of the
  example prints 36.13, and this follows from the table. 36.13 is used.
