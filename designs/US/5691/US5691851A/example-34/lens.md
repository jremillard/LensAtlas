# Zoom lens, 7 elements, 28.84 to 82.5 mm, f/4 to 9

- lens: US5691851A/example-34
- source: US5691851A
- example: Example 34, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 82.5
- f_number: 4 to 9
- half_field_deg: 36.9 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 28.84 to 82.5 mm at f/4 to 9, with a half field of 36.9 to 14.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4 | 36.9 | 8 | 1.81 | 2.2 | 17.5 | 7.638772 |
| 2 | 50.41 | not given | not given | 11.03 | 4.98 | 3.83 | 2.3 | 43.790437 |
| 3 | 82.5 | 9 | 14.7 | 0.8 | 6.63 | 8.79 | 1.11 | 69.451603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -123.61 | 1.1 | 1.48749 / 70.2 | element 1 |
| 2 | 22.07 | 2 | 1.69895 / 30.1 | element 2 |
| 3 | 24.81 | d3 | air |  |
| 4 | 14.41 | 1.1 | 1.84666 / 23.8 | element 3 |
| 5 | 14.12 | 2.3 | 1.48749 / 70.2 | element 4 |
| 6 | -97.46 | d6 | air |  |
| 7 | infinity | 3.5 | air | stop |
| 8 | -20.74 | 3.7 | 1.80518 / 25.4 | element 5, asphere |
| 9 | -80.11 | d9 | air |  |
| 10 | 807.66 | 5 | 1.6968 / 55.5 | element 6 |
| 11 | -15.6 | d11 | air | asphere |
| 12 | -23.37 | 1.8 | 1.51633 / 64.2 | element 7, asphere |
| 13 | 113.71 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 5.582 | -3.622E-06 | 6.476E-08 |
| 11 | -1.859 | -4.28E-05 | 3.515E-10 |
| 12 | 1.069 | 1.488E-05 | 1.182E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 34 in text.md |
| f_2 | focal length | position 2 | 50.41 | mm | 0.202 | printed | lens table of Example 34 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Example 34 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
