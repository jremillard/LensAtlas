# Zoom lens, 13 elements, 28.8 to 101.5 mm, f/4.3 to 9

- lens: US5523888A/example-11
- source: US5523888A
- example: Example 11, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.5
- f_number: 4.3 to 9
- half_field_deg: 36.9 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and 2 aspheric
surfaces. The focal length is 28.8 to 101.5 mm at f/4.3 to 9, with a half field of 36.9 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.3 | 36.9 | 9.3 | 0.86 | 9.21 | 6.194503 |
| 2 | 54.07 | not given | not given | 5.64 | 5.2 | 3.96 | 22.945768 |
| 3 | 101.5 | 9 | 12.05 | 0.71 | 8.97 | 1.05 | 49.504723 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.26 | 3 | 1.51633 / 64.2 | element 1 |
| 2 | -55.45 | 0.75 | air |  |
| 3 | -34.98 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 17.23 | 3.35 | 1.84665 / 23.8 | element 3 |
| 5 | 74.82 | d5 | air |  |
| 6 | 16.04 | 1 | 1.84665 / 23.8 | element 4 |
| 7 | 11.7 | 4.3 | 1.48749 / 70.2 | element 5 |
| 8 | -20.39 | 1 | 1.84665 / 23.8 | element 6 |
| 9 | -28.11 | d9 | air |  |
| 10 | infinity | 3.5 | air | stop |
| 11 | -24.12 | 2.3 | 1.80518 / 25.4 | element 7, asphere |
| 12 | -47.22 | 0.33 | air |  |
| 13 | -38.22 | 1.2 | 1.65159 / 58.5 | element 8 |
| 14 | 1021.77 | 5.08 | 1.74319 / 49.3 | element 9 |
| 15 | -13.86 | 0.3 | air | asphere |
| 16 | -19.02 | 2.5 | 1.51633 / 64.2 | element 10 |
| 17 | -15.76 | d17 | air |  |
| 18 | -31.65 | 2.3 | 1.84665 / 23.8 | element 11 |
| 19 | -20.36 | 0.73 | air |  |
| 20 | -24.73 | 1.3 | 1.69679 / 55.5 | element 12 |
| 21 | -1409.3 | 3.58 | air |  |
| 22 | -22.15 | 1.5 | 1.77249 / 49.6 | element 13 |
| 23 | 119.15 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 4.711 | -8.846E-05 | -3.733E-07 | -4.433E-09 |
| 15 | -2.631 | -1.203E-04 | 1.755E-07 | -1.028E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 54.07 | mm | 0.216 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 101.5 | mm | 0.406 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
