# Zoom lens, 11 elements, 1 to 12.65 mm, f/1.8 to 1.9

- lens: US5530592A/example-11
- source: US5530592A
- example: Example 11, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.65
- f_number: 1.8 to 1.9
- half_field_deg: 33.1 to 2.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 11
elements and one aspheric surface. The focal length is 1 to 12.65 mm at f/1.8 to 1.9, with a half
field of 33.1 to 2.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 33.1 | 0.24 | 6.38 | 2.37 | 0.736218 |
| 2 | 3.42 | not given | not given | 3.87 | 1.96 | 2.31 | 1.5781 |
| 3 | 12.65 | 1.9 | 2.95 | 6.29 | 0.33 | 2.37 | 0.745379 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.928 | 0.391 | 1.80518 / 25.4 | element 1 |
| 2 | 8.368 | 0.312 | air |  |
| 3 | 11.877 | 1.13 | 1.6968 / 55.5 | element 2 |
| 4 | -36.615 | 0.043 | air |  |
| 5 | 6.411 | 1.195 | 1.6968 / 55.5 | element 3 |
| 6 | 66.685 | d6 | air |  |
| 7 | 9.469 | 0.173 | 1.883 / 40.8 | element 4 |
| 8 | 1.788 | 0.82 | air |  |
| 9 | -3.019 | 0.152 | 1.6968 / 55.5 | element 5 |
| 10 | 3.123 | 0.217 | air |  |
| 11 | 3.695 | 0.5 | 1.84666 / 23.8 | element 6 |
| 12 | -14.962 | d12 | air |  |
| 13 | infinity | 1.413 | air | stop |
| 14 | 5.247 | 0.652 | 1.60342 / 38 | element 7, asphere |
| 15 | 17.26 | d15 | air |  |
| 16 | -13.719 | 0.434 | 1.51633 / 64.2 | element 8 |
| 17 | -5.243 | 0.032 | air |  |
| 18 | 7.556 | 0.195 | 1.80518 / 25.4 | element 9 |
| 19 | 2.779 | 0.869 | 1.48749 / 70.2 | element 10 |
| 20 | -23.427 | 0.032 | air |  |
| 21 | 3.644 | 0.434 | 1.48749 / 70.2 | element 11 |
| 22 | -16.329 | 0.869 | air |  |
| 23 | infinity | 0.543 | 1.51633 / 64.2 |  |
| 24 | infinity | 3.26 | 1.60342 / 38 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.2612 | -2.388E-03 | 2.364E-04 | -6.451E-05 | -3.051E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 3.42 | mm | 0.0137 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 12.65 | mm | 0.0506 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
