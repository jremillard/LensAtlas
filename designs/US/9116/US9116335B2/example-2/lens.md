# Zoom lens, 11 elements, 4.94 to 78.8 mm, f/3.51 to 6.08

- lens: US9116335B2/example-2
- source: US9116335B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.94 to 78.8
- f_number: 3.51 to 6.08
- half_field_deg: 34.61 to 2.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 5 aspheric surfaces. The focal length is 4.94 to 78.8 mm
at f/3.51 to 6.08, with a half field of 34.61 to 2.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.94 | 3.51 | 34.61 | 0.65 | 22 | 5.39 | 5.25 |
| 2 | 27.92 | 5.15 | 7.9 | 19.28 | 3.81 | 4.85 | 14.33 |
| 3 | 78.8 | 6.08 | 2.82 | 29.23 | 0.7 | 22.54 | 4.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.769 | 0.6 | 1.85478 / 24.8 | element 1 |
| 2 | 24.756 | 2.65 | 1.497 / 81.5 | element 2 |
| 3 | 113.872 | 0.2 | air |  |
| 4 | 33.575 | 1.9 | 1.6968 / 55.5 | element 3 |
| 5 | 199.347 | d5 | air |  |
| 6 | -53.794 | 0.6 | 1.5311 / 55.9 | element 4, asphere |
| 7 | 6.374 | 4.39 | air | asphere |
| 8 | -40.478 | 0.5 | 1.72916 / 54.7 | element 5 |
| 9 | 16.817 | 0.2 | air |  |
| 10 | 10.458 | 1.15 | 1.92286 / 18.9 | element 6 |
| 11 | 18.086 | d11 | air |  |
| 12 | 4.316 | 1.1 | 1.55332 / 71.7 | element 7, asphere |
| 13 | 8.995 | 0.5 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 6.58 | 0.7 | 1.8 / 29.8 | element 8 |
| 16 | 3.91 | 0.4 | air |  |
| 17 | 7.879 | 1.1 | 1.5311 / 55.9 | element 9, asphere |
| 18 | -287.147 | d18 | air | asphere |
| 19 | 24.71 | 1.3 | 1.7725 / 49.6 | element 10 |
| 20 | -15.363 | 0.3 | 1.80518 / 25.4 | element 11 |
| 21 | -151.119 | d21 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.1 |  |
| 23 | infinity | 3.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -237.254 | 9.89982E-05 | -3.45844E-07 | -1.61877E-08 | 6.42112E-11 | 7.73097E-13 |
| 7 | -0.00994846 | 3.05312E-04 | -3.94194E-06 | 3.79377E-07 | 7.12792E-10 | -2.08402E-10 |
| 12 | -0.119416 | -3.75959E-04 | 1.11166E-05 | -2.50759E-06 | 3.68639E-07 | 1.92398E-08 |
| 17 | -0.782984 | 5.96118E-04 | -1.35936E-04 | 9.40146E-06 | -1.46695E-06 | -1.29864E-06 |
| 18 | -124244 | -2.11789E-04 | 2.58967E-06 | 7.82902E-06 | -8.76763E-06 | 5.50743E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.94 | mm | 0.0198 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 10.26 | mm | 0.041 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 27.92 | mm | 0.112 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 19.35 | mm | 0.0774 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 78.8 | mm | 0.315 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 9.66 | mm | 0.0394 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 9.74841), `bf_2` (calculated 18.8313), `bf_3` (calculated 9.16416). The patent means
  something else, or the number was misread.
