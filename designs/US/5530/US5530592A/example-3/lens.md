# Zoom lens, 12 elements, 1 to 10 mm, f/1.65 to 1.85

- lens: US5530592A/example-3
- source: US5530592A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65 to 1.85
- half_field_deg: 28.2 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements and one aspheric surface. The focal length is 1 to 10 mm at f/1.65 to 1.85, with a half
field of 28.2 to 3.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.2 | 0.28 | 5.35 | 2.46 | 0.727946 |
| 2 | 3.17 | not given | not given | 3.33 | 2.3 | 1.89 | 1.298148 |
| 3 | 10 | 1.85 | 3.05 | 5.36 | 0.27 | 2.46 | 0.728401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.935 | 0.321 | 1.80518 / 25.4 | element 1 |
| 2 | 6.199 | 1.16 | 1.60311 / 60.7 | element 2 |
| 3 | -46.242 | 0.035 | air |  |
| 4 | 6.062 | 0.642 | 1.6968 / 55.5 | element 3 |
| 5 | 18.709 | d5 | air |  |
| 6 | 5.215 | 0.142 | 1.883 / 40.8 | element 4 |
| 7 | 1.64 | 0.653 | air |  |
| 8 | -2.61 | 0.142 | 1.6968 / 55.5 | element 5 |
| 9 | 2.588 | 0.178 | air |  |
| 10 | 3.06 | 0.392 | 1.84666 / 23.8 | element 6 |
| 11 | -19.876 | d11 | air |  |
| 12 | infinity | 0.267 | air | stop |
| 13 | 8.618 | 0.714 | 1.60342 / 38 | element 7, asphere |
| 14 | -1.616 | 0.142 | 1.7725 / 49.6 | element 8 |
| 15 | -19.46 | d15 | air |  |
| 16 | -104.168 | 0.446 | 1.51633 / 64.2 | element 9 |
| 17 | -4.034 | 0.026 | air |  |
| 18 | 8.573 | 0.178 | 1.84666 / 23.8 | element 10 |
| 19 | 2.919 | 0.714 | 1.48749 / 70.2 | element 11 |
| 20 | -11.679 | 0.026 | air |  |
| 21 | 3.431 | 0.5 | 1.51633 / 64.2 | element 12 |
| 22 | -22.41 | 0.714 | air |  |
| 23 | infinity | 0.446 | 1.51633 / 64.2 |  |
| 24 | infinity | 3.571 | 1.60342 / 38 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 8.75 | -4.632E-04 | 6.703E-04 | 7.613E-05 | 6.047E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 3.17 | mm | 0.0127 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
