# Zoom lens, 10 elements, 1 to 16 mm, f/1.65 to 2.87

- lens: US5712733A/example-5
- source: US5712733A
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16
- f_number: 1.65 to 2.87
- half_field_deg: 30.25 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 2 aspheric surfaces. The focal length is 1 to 16 mm at f/1.65 to 2.87, with a half
field of 30.25 to 2.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 30.25 | 0.22 | 5.78 | 2.46 | 1.476668 |
| 2 | 5.88 | not given | not given | 4.04 | 1.96 | 1.35 | 2.585263 |
| 3 | 16 | 2.87 | 2.1 | 5.12 | 0.88 | 2.68 | 1.255535 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.951 | 0.31 | 1.84666 / 23.8 | element 1 |
| 2 | 5.725 | 1.2 | 1.603412 / 60.7 | element 2 |
| 3 | -107.51 | 0.05 | air |  |
| 4 | 5.361 | 0.73 | 1.712995 / 53.8 | element 3 |
| 5 | 15.593 | d5 | air |  |
| 6 | 14.951 | 0.14 | 1.772499 / 49.6 | element 4 |
| 7 | 1.359 | 0.61 | air |  |
| 8 | -2.942 | 0.14 | 1.696797 / 55.5 | element 5 |
| 9 | 2.942 | 0.18 | air |  |
| 10 | 2.971 | 0.36 | 1.84666 / 23.8 | element 6 |
| 11 | 33.715 | d11 | air |  |
| 12 | infinity | 0.26 | air | stop |
| 13 | 4.129 | 1.07 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -3.446 | 0.17 | 1.834 / 37.2 | element 8 |
| 15 | -6.892 | d15 | air |  |
| 16 | 3.068 | 0.17 | 1.84666 / 23.8 | element 9 |
| 17 | 1.775 | 0.02 | air |  |
| 18 | 1.816 | 0.99 | 1.583126 / 59.4 | element 10 |
| 19 | -6.754 | 0.71 | air | asphere |
| 20 | infinity | 1.03 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.8542 | -4.817E-03 | -3.602E-04 | 9.95E-07 | 6.594E-06 |
| 19 | 13.35 | 1.032E-02 | -1.214E-03 | 2.264E-05 | 3.33E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 5.88 | mm | 0.0235 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
