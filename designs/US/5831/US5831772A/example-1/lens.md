# Zoom lens, 9 elements, 39.14 to 104.88 mm, f/4.1 to 8.2

- lens: US5831772A/example-1
- source: US5831772A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 104.88
- f_number: 4.1 to 8.2
- half_field_deg: 28.95 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 9 elements and one
aspheric surface. The focal length is 39.14 to 104.88 mm at f/4.1 to 8.2, with a half field of 28.95
to 11.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39.14 | 4.1 | 28.95 | 3.06 | 13.53 | 6.000596 |
| 2 | 64.06 | not given | not given | 10.06 | 6.39 | 23.237536 |
| 3 | 104.88 | 8.2 | 11.65 | 15.42 | 1.25 | 50.390463 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.11 | 1.3 | 1.84666 / 23.9 | element 1 |
| 2 | 22.29 | 0.5 | air |  |
| 3 | 18.14 | 2.3 | 1.48749 / 70.2 | element 2 |
| 4 | 102.18 | d4 | air |  |
| 5 | infinity | 2.1 | air | stop |
| 6 | -15.71 | 2.45 | 1.48749 / 70.2 | element 3 |
| 7 | 165.2 | 1 | air |  |
| 8 | 155.07 | 2.5 | 1.80518 / 25.4 | element 4 |
| 9 | -39.18 | 2.5 | air |  |
| 10 | 31.52 | 1.4 | 1.84666 / 23.9 | element 5 |
| 11 | 13.51 | 4.8 | 1.58313 / 59.4 | element 6 |
| 12 | -24.33 | d12 | air | asphere |
| 13 | -25.09 | 2.5 | 1.84666 / 23.8 | element 7 |
| 14 | -17.97 | 0.2 | air |  |
| 15 | -25.89 | 1.4 | 1.713 / 53.8 | element 8 |
| 16 | -188.79 | 4.26 | air |  |
| 17 | -19.44 | 1.7 | 1.72 / 50.3 | element 9 |
| 18 | -88.56 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.338 | 1.03E-05 | -3.79E-08 | 1.22E-09 | -2.83E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 64.06 | mm | 0.256 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 104.88 | mm | 0.42 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
