# Zoom lens, 8 elements, 6.78 to 32.36 mm, f/3.28 to 5.71

- lens: US7561344B2/example-4
- source: US7561344B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.78 to 32.36
- f_number: 3.28 to 5.71
- half_field_deg: 29 to 6.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 8 elements and 3 aspheric surfaces. The focal length is 6.78 to 32.36 mm
at f/3.28 to 5.71, with a half field of 29 to 6.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.78 | 3.28 | 29 | 1.8 | 15.15 | 5.19 | 1.45 | 2.809881 |
| 2 | 13.75 | 4.33 | 15.3 | 4.99 | 5.81 | 9.2 | 2.84 | 2.815671 |
| 3 | 32.36 | 5.71 | 6.6 | 15.16 | 1.41 | 15.64 | 1.08 | 2.818288 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.751 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 15.33 | 3.3 | 1.772499 / 49.6 | element 2 |
| 3 | 135.311 | d3 | air |  |
| 4 | -57.014 | 1.3 | 1.86153 / 40.4 | element 3, asphere |
| 5 | 5.643 | 2.16 | air | asphere |
| 6 | 9.619 | 1.7 | 1.92286 / 18.9 | element 4 |
| 7 | 20.484 | d7 | air |  |
| 8 | 7.587 | 2.2 | 1.51948 / 61.8 | element 5, asphere |
| 9 | -15.058 | 0.32 | air |  |
| 10 | 6.462 | 1.6 | 1.772499 / 49.6 | element 6 |
| 11 | 15.488 | 1.1 | 1.84666 / 23.9 | element 7 |
| 12 | 4.018 | d12 | air |  |
| 13 | 9.638 | 2.1 | 1.48749 / 70.2 | element 8 |
| 14 | -225.919 | d14 | air |  |
| 15 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.48921E-04 | -1.97347E-06 | 0 | 0 |
| 5 | -2.86375 | 1.85358E-03 | -2.41558E-05 | 8.96295E-07 | -1.58748E-08 |
| 8 | -2.3366 | 1.30026E-04 | 1.26205E-05 | -1.57731E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.78 | mm | 0.0271 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.46 | mm | 0.0178 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13.75 | mm | 0.055 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.85 | mm | 0.0234 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 32.36 | mm | 0.129 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
