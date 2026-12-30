# Zoom lens, 11 elements, 4.72 to 47 mm, f/2.83 to 5.7

- lens: US7463426B2/example-2
- source: US7463426B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.72 to 47
- f_number: 2.83 to 5.7
- half_field_deg: 36.9 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image pickup apparatus". It has 11 elements
and 4 aspheric surfaces. The focal length is 4.72 to 47 mm at f/2.83 to 5.7, with a half field of
36.9 to 4.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.72 | 2.83 | 36.9 | 0.5 | 20.35 | 8.31 | 0.05 | 0.317361 |
| 2 | 20.18 | not given | not given | 20.41 | 6.37 | 11.74 | 4.76 | 0.310974 |
| 3 | 47 | 5.7 | 4.3 | 30.19 | 0.53 | 19.73 | 2.21 | 0.304867 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.973 | 1.4 | 1.84666 / 23.9 | element 1 |
| 2 | 30.798 | 4.5 | 1.48749 / 70.2 | element 2 |
| 3 | 122.673 | 0.15 | air |  |
| 4 | 51.633 | 3 | 1.48749 / 70.2 | element 3 |
| 5 | -1754.434 | d5 | air |  |
| 6 | 90.693 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 10.669 | 4 | air |  |
| 8 | infinity | 16 | 1.7725 / 49.6 |  |
| 9 | infinity | 1.72 | air |  |
| 10 | -22.899 | 0.8 | 1.883 / 40.8 | element 5 |
| 11 | 10.079 | 2.51 | 1.84666 / 23.9 | element 6 |
| 12 | -67.22 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 6.982 | 2.2 | 1.6935 / 53.2 | element 7, asphere |
| 15 | -93.887 | 0.12 | air | asphere |
| 16 | 6.533 | 1.7 | 1.7 / 48.1 | element 8 |
| 17 | -345.297 | 0.5 | 1.80518 / 25.4 | element 9 |
| 18 | 4.388 | d18 | air |  |
| 19 | -4.814 | 0.8 | 1.5927 / 35.3 | element 10 |
| 20 | -8.501 | d20 | air |  |
| 21 | -329.8 | 2.5 | 1.73077 / 40.5 | element 11, asphere |
| 22 | -7.419 | 1.5 | air | asphere |
| 23 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -2.24473 | 9.14803E-04 | 1.12793E-05 | 4.60802E-07 | 1.23365E-07 |
| 15 | 79.6496 | 5.84958E-04 | 2.07949E-05 | 3.35953E-07 | 2.42783E-07 |
| 21 | -3714160 | 6.20063E-04 | -3.6536E-05 | 2.12651E-06 | -7.06009E-08 |
| 22 | -5.42295 | -2.67263E-04 | 1.60929E-05 | -2.79043E-07 | -2.2283E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.72 | mm | 0.0189 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 20.18 | mm | 0.0807 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 47 | mm | 0.188 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
