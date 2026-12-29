# Zoom lens, 7 elements, 28.84 to 87.45 mm, f/3.7 to 8.2

- lens: US5691851A/example-35
- source: US5691851A
- example: Example 35, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 87.45
- f_number: 3.7 to 8.2
- half_field_deg: 36.9 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 28.84 to 87.45 mm at f/3.7 to 8.2, with a half field of 36.9 to 13.9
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
| 1 | 28.84 | 3.7 | 36.9 | 8.08 | 1 | 2.3 | 17.11 | 8.298642 |
| 2 | 50.51 | not given | not given | 10.66 | 5.66 | 4.19 | 5.04 | 37.1305 |
| 3 | 87.45 | 8.2 | 13.9 | 0.8 | 8.51 | 8.92 | 1.2 | 68.120026 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -109.72 | 1.1 | 1.48748 / 70.2 | element 1 |
| 2 | 24.66 | 2.5 | 1.72825 / 28.5 | element 2 |
| 3 | 33.81 | d3 | air |  |
| 4 | 15.87 | 1 | 1.84666 / 23.8 | element 3 |
| 5 | 14.55 | 2.5 | 1.48749 / 70.2 | element 4 |
| 6 | -65.38 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | -20.9 | 4.3 | 1.80518 / 25.4 | element 5, asphere |
| 9 | -163.07 | d9 | air |  |
| 10 | -4235.61 | 4 | 1.7725 / 49.6 | element 6 |
| 11 | -15.55 | d11 | air | asphere |
| 12 | -20.96 | 1.5 | 1.60311 / 60.7 | element 7, asphere |
| 13 | 210.55 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 5.877 | -7.777E-06 | 6.647E-07 |
| 11 | -1.389 | -2.774E-05 | 3.946E-09 |
| 12 | 1.037 | 1.854E-05 | 6.72E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 35 in text.md |
| f_2 | focal length | position 2 | 50.51 | mm | 0.202 | printed | lens table of Example 35 in text.md |
| f_3 | focal length | position 3 | 87.45 | mm | 0.35 | printed | lens table of Example 35 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
