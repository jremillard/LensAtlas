# Zoom lens, 11 elements, 1 to 10 mm, f/1.65 to 1.85

- lens: US5530592A/example-4
- source: US5530592A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65 to 1.85
- half_field_deg: 28.2 to 3.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 11
elements and 2 aspheric surfaces. The focal length is 1 to 10 mm at f/1.65 to 1.85, with a half
field of 28.2 to 3.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.2 | 0.19 | 5.35 | 2.88 | 0.539184 |
| 2 | 3.1 | not given | not given | 3.24 | 2.3 | 2.36 | 1.062066 |
| 3 | 10 | 1.85 | 3.65 | 5.27 | 0.27 | 2.88 | 0.547746 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.876 | 0.321 | 1.80518 / 25.4 | element 1 |
| 2 | 5.631 | 1.16 | 1.60311 / 60.7 | element 2 |
| 3 | -32.694 | 0.035 | air |  |
| 4 | 6.601 | 0.571 | 1.6968 / 55.5 | element 3 |
| 5 | 15.12 | d5 | air |  |
| 6 | 6.05 | 0.142 | 1.883 / 40.8 | element 4 |
| 7 | 1.679 | 0.703 | air |  |
| 8 | -2.707 | 0.142 | 1.6968 / 55.5 | element 5 |
| 9 | 2.918 | 0.178 | air |  |
| 10 | 3.235 | 0.392 | 1.84666 / 23.8 | element 6 |
| 11 | -23.215 | d11 | air |  |
| 12 | infinity | 0.267 | air | stop |
| 13 | 112.15 | 0.714 | 1.60342 / 38 | element 7, asphere |
| 14 | -1.888 | 0.142 | 1.804 / 46.6 | element 8 |
| 15 | -6.647 | d15 | air |  |
| 16 | 3.724 | 0.642 | 1.48749 / 70.2 | element 9 |
| 17 | -7.678 | 0.026 | air |  |
| 18 | 5.683 | 0.178 | 1.84666 / 23.8 | element 10 |
| 19 | 2.652 | 0.821 | 1.48749 / 70.2 | element 11 |
| 20 | -4.896 | 0.714 | air | asphere |
| 21 | infinity | 0.446 | 1.51633 / 64.2 |  |
| 22 | infinity | 3.571 | 1.60342 / 38 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 9.793 | -3.707E-03 | 3.379E-03 | -1.152E-03 | -4.489E-04 |
| 20 | -0.143 | 1.004E-02 | 9.089E-04 | -1.559E-04 | -2.526E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 3.1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
