# Zoom lens, 11 elements, 1 to 10 mm, f/1.65 to 1.8

- lens: US5530592A/example-5
- source: US5530592A
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65 to 1.8
- half_field_deg: 28.2 to 3.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 11
elements and 2 aspheric surfaces. The focal length is 1 to 10 mm at f/1.65 to 1.8, with a half field
of 28.2 to 3.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.2 | 0.19 | 5.35 | 2.25 | 0.25847 |
| 2 | 3.08 | not given | not given | 3.24 | 2.3 | 1.75 | 0.757066 |
| 3 | 10 | 1.8 | 3.65 | 5.27 | 0.27 | 2.25 | 0.266902 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.706 | 0.321 | 1.80518 / 25.4 | element 1 |
| 2 | 5.409 | 1.16 | 1.51633 / 64.2 | element 2 |
| 3 | 1713.793 | 0.035 | air |  |
| 4 | 6.342 | 0.625 | 1.6968 / 55.5 | element 3 |
| 5 | 31.759 | d5 | air |  |
| 6 | 4.624 | 0.142 | 1.883 / 40.8 | element 4 |
| 7 | 1.649 | 0.722 | air |  |
| 8 | -2.569 | 0.142 | 1.6968 / 55.5 | element 5 |
| 9 | 2.896 | 0.178 | air |  |
| 10 | 3.254 | 0.392 | 1.84666 / 23.8 | element 6 |
| 11 | -34.333 | d11 | air |  |
| 12 | infinity | 0.267 | air | stop |
| 13 | 121.593 | 0.714 | 1.61293 / 37 | element 7, asphere |
| 14 | -1.968 | 0.142 | 1.7725 / 49.6 | element 8 |
| 15 | -6.912 | d15 | air |  |
| 16 | 3.821 | 0.642 | 1.51633 / 64.2 | element 9 |
| 17 | -5.79 | 0.026 | air |  |
| 18 | 5.124 | 0.178 | 1.84666 / 23.8 | element 10 |
| 19 | 2.187 | 0.535 | air |  |
| 20 | 2.335 | 0.821 | 1.48749 / 70.2 | element 11 |
| 21 | -4.801 | 0.714 | air | asphere |
| 22 | infinity | 0.446 | 1.51633 / 64.2 |  |
| 23 | infinity | 3.571 | 1.60342 / 38 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -4352 | -5.04E-03 | 1.88E-03 | -1.175E-03 | -2.798E-04 |
| 21 | -5.51 | 3.988E-03 | 5.564E-04 | 6.141E-04 | -2.209E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 3.08 | mm | 0.0123 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
