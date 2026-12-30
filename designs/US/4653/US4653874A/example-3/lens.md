# Zoom lens, 13 elements, 1 to 5.72 mm, f/1.4 to 2

- lens: US4653874A/example-3
- source: US4653874A
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.72
- f_number: 1.4 to 2
- half_field_deg: 25.95 to 4.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and 3 aspheric
surfaces. The focal length is 1 to 5.72 mm at f/1.4 to 2, with a half field of 25.95 to 4.85
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d18 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25.95 | 0.075 | 1.324 | 1.412 | 0.177 | 0.115985 |
| 2 | 3.69 | not given | not given | 2.322 | 0.548 | 0.569 | 1.02 | 0.116688 |
| 3 | 5.72 | 2 | 4.85 | 2.711 | 0.215 | 0.208 | 1.382 | 0.115652 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.178 | 0.66 | 1.60311 / 60.7 | element 1 |
| 2 | -7.584 | 0.03 | air |  |
| 3 | -9.307 | 0.27 | 1.58349 / 29.8 | element 2 |
| 4 | 5.377 | 0.03 | air |  |
| 5 | 3.125 | 0.78 | 1.49171 / 57.4 | element 3, asphere |
| 6 | -14.861 | d6 | air |  |
| 7 | 7.882 | 0.11 | 1.7725 / 49.6 | element 4 |
| 8 | 1.54 | 0.31 | air |  |
| 9 | -1.642 | 0.09 | 1.6968 / 55.5 | element 5 |
| 10 | 2.137 | 0.28 | 1.84665 / 23.9 | element 6 |
| 11 | -19.496 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 5.775 | 0.28 | 1.49171 / 57.4 | element 7 |
| 14 | -7.014 | 0.01 | air | asphere |
| 15 | 2.005 | 0.51 | 1.60311 / 60.7 | element 8 |
| 16 | -3.179 | 0.01 | air |  |
| 17 | 9.057 | 0.13 | 1.58349 / 29.8 | element 9 |
| 18 | 1.992 | d18 | air | asphere |
| 19 | 1.055 | 0.38 | 1.62299 / 58.2 | element 10 |
| 20 | 1.778 | 0.24 | air |  |
| 21 | 3.988 | 0.12 | 1.84665 / 23.9 | element 11 |
| 22 | 0.882 | 0.27 | air |  |
| 23 | 3.742 | 0.32 | 1.60311 / 60.7 | element 12 |
| 24 | -15.322 | 0.01 | air |  |
| 25 | 1.735 | 0.31 | 1.7725 / 49.6 | element 13 |
| 26 | -10.003 | 0.35 | air |  |
| 27 | infinity | 0.53 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -2.913E-03 | -4.691E-04 | -9.809E-06 |
| 14 | 0 | 3.34E-02 | 5.166E-03 | 1.111E-02 |
| 18 | 0 | 2.596E-02 | 6.554E-03 | 1.146E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 3.69 | mm | 0.0148 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 5.72 | mm | 0.0229 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
