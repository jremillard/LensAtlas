# Zoom lens, 13 elements, 7.51 to 21.23 mm, f/2.68

- lens: US6525885B2/embodiment-2
- source: US6525885B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.51 to 21.23
- f_number: 2.68
- half_field_deg: 33.2 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera and portable information
terminal device". It has 13 elements and 3 aspheric surfaces. The focal length is 7.51 to 21.23 mm
at f/2.68, with a half field of 33.2 to 12.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.51 | 2.68 | 33.2 | 1.4 | 12.3 | 5.819 | 5.011 | 6.285651 |
| 2 | 12.55 | not given | not given | 7 | 6.7 | 3.245 | 7.585 | 6.264592 |
| 3 | 21.23 | not given | 12.2 | 12.6 | 1.1 | 1.42 | 9.41 | 6.245571 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.17 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 29.478 | 2.74 | 1.7725 / 49.62 | element 2 |
| 3 | 127.5 | 0.1 | air |  |
| 4 | 22.349 | 2.44 | 1.7725 / 49.62 | element 3 |
| 5 | 56.773 | d5 | air |  |
| 6 | 1000 | 0.04 | 1.50703 / 53.43 | element 4, asphere |
| 7 | 151.049 | 0.96 | 1.8061 / 40.73 | element 5 |
| 8 | 6.787 | 2.91 | air |  |
| 9 | -15.102 | 1.32 | 1.60311 / 60.69 | element 6 |
| 10 | 9.19 | 3.78 | 1.834 / 37.34 | element 7 |
| 11 | -26.3 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 13.381 | 0.04 | 1.50703 / 53.43 | element 8, asphere |
| 14 | 14.483 | 4.96 | 1.58913 / 61.25 | element 9 |
| 15 | -20.252 | 0.1 | air |  |
| 16 | 11.816 | 3.24 | 1.7725 / 49.62 | element 10 |
| 17 | -53.71 | 0.8 | 1.80518 / 25.46 | element 11 |
| 18 | 7.3 | d18 | air |  |
| 19 | 14 | 3.18 | 1.58913 / 61.25 | element 12 |
| 20 | -66.205 | 0.04 | 1.50703 / 53.43 | element 13 |
| 21 | -49.895 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.07973E-04 | -1.95022E-06 | 3.30936E-08 |
| 13 | -5.84434 | 1.31144E-04 | 6.14724E-07 | -1.68267E-07 |
| 21 | 11.53148 | 1.63303E-04 | -3.95256E-06 | 1.19208E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.51 | mm | 0.03 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.55 | mm | 0.0502 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 21.23 | mm | 0.0849 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
