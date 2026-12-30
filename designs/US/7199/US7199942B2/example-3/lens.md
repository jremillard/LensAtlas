# Zoom lens, 11 elements, 6.28 to 62.82 mm, f/1.85 to 3

- lens: US7199942B2/example-3
- source: US7199942B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 62.82
- f_number: 1.85 to 3
- half_field_deg: 27.5 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the zoom lens system". It has 11 elements and 2 aspheric surfaces. The focal length is
6.28 to 62.82 mm at f/1.85 to 3, with a half field of 27.5 to 3 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.28 | 1.85 | 27.5 | 0.7 | 19.18 | 3.87 | 6.13 | 1.000309 |
| 2 | 19.39 | not given | not given | 12.16 | 7.72 | 1.65 | 8.34 | 1.00685 |
| 3 | 62.82 | 3 | 3 | 19.18 | 0.7 | 8.94 | 1.05 | 0.995232 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.104 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 21.717 | 4.8 | 1.51633 / 64.1 | element 2 |
| 3 | -446.101 | 0.2 | air |  |
| 4 | 20.034 | 3.1 | 1.603112 / 60.6 | element 3 |
| 5 | 69.438 | d5 | air |  |
| 6 | 55.981 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 6.599 | 2.59 | air |  |
| 8 | -24.148 | 0.6 | 1.48749 / 70.2 | element 5 |
| 9 | 12.501 | 0.87 | air |  |
| 10 | 11.342 | 1.35 | 1.92286 / 18.9 | element 6 |
| 11 | 26.476 | d11 | air |  |
| 12 | 8.969 | 2.79 | 1.6935 / 53.2 | element 7, asphere |
| 13 | -54.137 | 1.3 | air |  |
| 14 | infinity | 2.07 | air | stop |
| 15 | 59.56 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 6.958 | 0.37 | air | asphere |
| 17 | 10.684 | 2.44 | 1.48749 / 70.2 | element 9 |
| 18 | 228.828 | d18 | air |  |
| 19 | 12.58 | 2.39 | 1.834807 / 42.7 | element 10 |
| 20 | -15.412 | 0.6 | 1.761821 / 26.5 | element 11 |
| 21 | -1232.856 | d21 | air |  |
| 22 | infinity | 2.21 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | -0.352744 | -7.91814E-05 | -1.0212E-06 |
| 16 | -0.438557 | 2.54699E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 19.39 | mm | 0.0776 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 62.82 | mm | 0.251 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
