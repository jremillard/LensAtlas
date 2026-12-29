# Zoom lens, 9 elements, 23.58 to 91 mm, f/5.7 to 9.9

- lens: US6075654A/table-5
- source: US6075654A
- example: Table 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.58 to 91
- f_number: 5.7 to 9.9
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 9
elements and 4 aspheric surfaces. The focal length is 23.58 to 91 mm at f/5.7 to 9.9, with a half
field of 35 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 23.58 | 5.7 | 35 | 1.807 | 7.449 | 4.240066 |
| 2 | 91 | 9.9 | not given | 7.758 | 1.498 | 49.919391 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.737 | 1.81 | 1.61713 / 36.3 | element 1 |
| 2 | -78.544 | 0.43 | air |  |
| 3 | -26.535 | 1.2 | 1.83399 / 39.6 | element 2 |
| 4 | 20.14 | 0.1 | air |  |
| 5 | 10.349 | 2.55 | 1.48749 / 70.4 | element 3 |
| 6 | -111.277 | 2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -6.934 | 1 | 1.49313 / 65.3 | element 4 |
| 9 | -10.401 | 0.1 | air |  |
| 10 | 16.401 | 2 | 1.48749 / 70.4 | element 5 |
| 11 | -18.972 | 0.1 | air |  |
| 12 | 27.953 | 1 | 1.834 / 23.3 | element 6 |
| 13 | 16.489 | 0.7 | air |  |
| 14 | 646.702 | 1.74 | 1.66772 / 32.3 | element 7, asphere |
| 15 | -15.366 | d15 | air | asphere |
| 16 | -10.322 | 1.4 | 1.49023 / 57.5 | element 8, asphere |
| 17 | -15.072 | 1.56 | air | asphere |
| 18 | -9.548 | 1.3 | 1.63761 / 59.6 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.0071121 | -5.728295E-05 | -3.671467E-07 | -3.56737E-09 | -3.950692E-11 |
| 15 | -0.4712156 | 7.899837E-05 | 4.097778E-07 | 4.680953E-09 | 5.80968E-11 |
| 16 | -2.016755 | 5.669092E-05 | 6.456437E-07 | 2.976102E-09 | 2.006505E-11 |
| 17 | 0.8005471 | -6.358267E-06 | -5.801036E-07 | -8.519794E-10 | 4.723598E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.58 | mm | 0.0943 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 91 | mm | 0.364 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
