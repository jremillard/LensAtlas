# Zoom lens, 6 elements, 36.2 to 67.99 mm, f/3.9 to 7.3

- lens: US5585971A/example-1
- source: US5585971A
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.99
- f_number: 3.9 to 7.3
- half_field_deg: 30.9 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized variable magnification lens". It
has 6 elements and 2 aspheric surfaces. The focal length is 36.2 to 67.99 mm at f/3.9 to 7.3, with a
half field of 30.9 to 17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 36.2 | 3.9 | 30.9 | 10.31 | 10.008086 |
| 2 | 47.33 | not given | not given | 5.78 | 21.328481 |
| 3 | 67.99 | 7.3 | 17.65 | 1.3 | 42.350345 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.57 | 1.8 | 1.51633 / 64.2 | element 1 |
| 2 | 12.445 | 1.25 | air |  |
| 3 | -71.488 | 1.3 | 1.64769 / 33.8 | element 2 |
| 4 | 127.939 | 2.19 | air | asphere |
| 5 | infinity | 2 | air | stop |
| 6 | 62.401 | 1 | 1.84666 / 23.8 | element 3 |
| 7 | 34.534 | 3.13 | 1.51633 / 64.2 | element 4 |
| 8 | -12.82 | d8 | air |  |
| 9 | -33.619 | 2.43 | 1.64769 / 33.8 | element 5 |
| 10 | -21.778 | 4.84 | air | asphere |
| 11 | -10.476 | 1.2 | 1.60311 / 60.7 | element 6 |
| 12 | -84.247 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.35588E-04 | 1.15092E-06 | 0 | 0 |
| 10 | 0 | -4.67616E-05 | -1.01744E-07 | -4.93564E-09 | 7.00164E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 47.33 | mm | 0.189 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 67.99 | mm | 0.272 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
