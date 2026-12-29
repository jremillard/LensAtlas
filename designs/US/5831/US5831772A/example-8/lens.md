# Zoom lens, 9 elements, 39.3 to 104.29 mm, f/3.9 to 8.2

- lens: US5831772A/example-8
- source: US5831772A
- example: Example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 104.29
- f_number: 3.9 to 8.2
- half_field_deg: 28.8 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 9 elements and one
aspheric surface. The focal length is 39.3 to 104.29 mm at f/3.9 to 8.2, with a half field of 28.8
to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 3.9 | 28.8 | 3 | 11.92 | 7.103958 |
| 2 | 65.06 | not given | not given | 8.21 | 5.53 | 25.46806 |
| 3 | 104.29 | 8.2 | 11.7 | 16.9 | 1.14 | 47.8105 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.55 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 23.75 | 0.5 | air |  |
| 3 | 20.34 | 2.5 | 1.48749 / 70.2 | element 2 |
| 4 | 201.6 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -16.41 | 1.2 | 1.51633 / 64.2 | element 3 |
| 7 | 62.12 | 6.4 | 1.6398 / 34.5 | element 4 |
| 8 | -25.54 | 4 | air |  |
| 9 | 90.74 | 6 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -10.7 | 1.1 | 1.84666 / 23.9 | element 6 |
| 11 | -17.62 | d11 | air |  |
| 12 | -34.36 | 2.3 | 1.84666 / 23.8 | element 7 |
| 13 | -21.02 | 0.12 | air |  |
| 14 | -34.8 | 1.4 | 1.713 / 53.8 | element 8 |
| 15 | 217.69 | 5 | air |  |
| 16 | -17.02 | 1.7 | 1.713 / 53.8 | element 9 |
| 17 | -90.19 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0 | -1.364E-05 | 4.224E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 65.06 | mm | 0.26 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 104.29 | mm | 0.417 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the text prints B = -1.364e5 for surface 9. The minus sign of the exponent is missing, as
  example 7 and the spots show.
