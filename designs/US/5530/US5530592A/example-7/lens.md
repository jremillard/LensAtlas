# Zoom lens, 12 elements, 1 to 10 mm, f/1.65 to 1.96

- lens: US5530592A/example-7
- source: US5530592A
- example: Example 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65 to 1.96
- half_field_deg: 28.2 to 3.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements and one aspheric surface. The focal length is 1 to 10 mm at f/1.65 to 1.96, with a half
field of 28.2 to 3.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.2 | 0.25 | 5.35 | 2.49 | 0.712156 |
| 2 | 3.14 | not given | not given | 3.3 | 2.3 | 1.92 | 1.285218 |
| 3 | 10 | 1.96 | 3.65 | 5.33 | 0.27 | 2.49 | 0.718202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.989 | 0.285 | 1.80518 / 25.4 | element 1 |
| 2 | 6.175 | 0.257 | air |  |
| 3 | 7.871 | 0.803 | 1.497 / 81.6 | element 2 |
| 4 | -80.049 | 0.089 | air |  |
| 5 | 5.647 | 0.857 | 1.6968 / 55.5 | element 3 |
| 6 | 85.989 | d6 | air |  |
| 7 | 4.788 | 0.142 | 1.883 / 40.8 | element 4 |
| 8 | 1.628 | 0.691 | air |  |
| 9 | -2.589 | 0.142 | 1.6968 / 55.5 | element 5 |
| 10 | 2.635 | 0.178 | air |  |
| 11 | 3.131 | 0.357 | 1.84666 / 23.8 | element 6 |
| 12 | -21.153 | d12 | air |  |
| 13 | infinity | 0.267 | air | stop |
| 14 | 8.729 | 0.678 | 1.61293 / 37 | element 7, asphere |
| 15 | -1.896 | 0.046 | air |  |
| 16 | -1.765 | 0.142 | 1.7725 / 49.6 | element 8 |
| 17 | -12.326 | d17 | air |  |
| 18 | -28.412 | 0.464 | 1.48749 / 70.2 | element 9 |
| 19 | -4.142 | 0.026 | air |  |
| 20 | 8.004 | 0.16 | 1.84666 / 23.8 | element 10 |
| 21 | 2.872 | 0.678 | 1.48749 / 70.2 | element 11 |
| 22 | -12.333 | 0.026 | air |  |
| 23 | 3.713 | 0.535 | 1.51633 / 64.2 | element 12 |
| 24 | -11.186 | 0.714 | air |  |
| 25 | infinity | 0.446 | 1.51633 / 64.2 |  |
| 26 | infinity | 3.571 | 1.60342 / 38 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 9.785 | 8.82E-04 | 2.131E-03 | -2.658E-05 | 2.341E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 3.14 | mm | 0.0126 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
