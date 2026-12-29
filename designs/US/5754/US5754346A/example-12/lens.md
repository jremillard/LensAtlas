# Zoom lens, 9 elements, 1 to 12.4 mm, f/1.85 to 2.8

- lens: US5754346A/example-12
- source: US5754346A
- example: Example 12, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.4
- f_number: 1.85 to 2.8
- half_field_deg: 34.9 to 3.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and one
aspheric surface. The focal length is 1 to 12.4 mm at f/1.85 to 2.8, with a half field of 34.9 to
3.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.9 | 0.17 | 4.69 | 2.28 | 0.926082 |
| 2 | 5.64 | not given | not given | 3.37 | 0.64 | 1.29 | 2.762145 |
| 3 | 12.4 | 2.8 | 3.21 | 4.75 | 0.26 | 1.99 | 1.062179 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.149 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 6.291 | 0.24 | air |  |
| 3 | 9.593 | 0.79 | 1.72 / 50.3 | element 2 |
| 4 | -29.057 | 0.04 | air |  |
| 5 | 4.813 | 0.82 | 1.72 / 50.3 | element 3 |
| 6 | 62.318 | d6 | air |  |
| 7 | 8.941 | 0.17 | 1.7725 / 49.6 | element 4 |
| 8 | 1.557 | 0.65 | air |  |
| 9 | -3.481 | 0.15 | 1.72 / 50.3 | element 5 |
| 10 | 1.884 | 0.22 | air |  |
| 11 | 2.39 | 0.52 | 1.84666 / 23.8 | element 6 |
| 12 | 11.855 | d12 | air |  |
| 13 | infinity | 0.33 | air | stop |
| 14 | 5.509 | 0.76 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -4.896 | d15 | air |  |
| 16 | 3.075 | 0.17 | 1.84666 / 23.8 | element 8 |
| 17 | 1.666 | 0.04 | air |  |
| 18 | 1.721 | 0.83 | 1.48749 / 70.2 | element 9 |
| 19 | -3.168 | 1.09 | air |  |
| 20 | infinity | 1.09 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.133355 | -7.35256E-03 | -2.94738E-04 | -2.09849E-04 | 5.67115E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 5.64 | mm | 0.0226 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 12.4 | mm | 0.051 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
