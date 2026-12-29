# Zoom lens, 9 elements, 23.3 to 87.19 mm, f/5.7 to 9.9

- lens: US6075654A/table-1
- source: US6075654A
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.3 to 87.19
- f_number: 5.7 to 9.9
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 9
elements and 4 aspheric surfaces. The focal length is 23.3 to 87.19 mm at f/5.7 to 9.9, with a half
field of 36.9 degrees. The table gives 2 positions.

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
| 1 | 23.3 | 5.7 | 36.9 | 2.245 | 7.251 | 3.926311 |
| 2 | 87.19 | 9.9 | not given | 7.898 | 1.598 | 47.246817 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.238 | 2.37 | 1.54977 / 45.7 | element 1 |
| 2 | -43.248 | 0.28 | air |  |
| 3 | -26.63 | 1 | 1.834 / 44.6 | element 2 |
| 4 | 11.946 | 0.48 | air |  |
| 5 | 8.516 | 1.88 | 1.48749 / 70.4 | element 3 |
| 6 | 1004.965 | 2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -5.5 | 1 | 1.5599 / 62.7 | element 4 |
| 9 | -6.949 | 0.1 | air |  |
| 10 | 14.861 | 2.49 | 1.48749 / 70.4 | element 5 |
| 11 | -13.653 | 0.1 | air |  |
| 12 | 33.108 | 1 | 1.834 / 28.1 | element 6 |
| 13 | 18.773 | 0.84 | air |  |
| 14 | -147.781 | 1.34 | 1.77878 / 28.9 | element 7, asphere |
| 15 | -23.762 | d15 | air | asphere |
| 16 | -11.002 | 1.4 | 1.49023 / 57.5 | element 8, asphere |
| 17 | -17.215 | 1.6 | air | asphere |
| 18 | -9.896 | 1.3 | 1.67591 / 57.7 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.0071544 | -7.383967E-05 | -6.444249E-07 | -4.47509E-09 | -2.929433E-11 |
| 15 | -0.5303692 | 8.646637E-05 | 8.99829E-07 | 6.119405E-09 | 3.208212E-11 |
| 16 | -2.4509851 | 6.858445E-05 | 4.413023E-07 | 1.518316E-10 | 1.875292E-11 |
| 17 | 0.9779295 | -1.696209E-05 | -9.580998E-07 | -3.717931E-09 | 8.695185E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.3 | mm | 0.0932 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 87.19 | mm | 0.349 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
