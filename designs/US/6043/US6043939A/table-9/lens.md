# Zoom lens, 9 elements, 23.83 to 87.05 mm, f/5.7 to 9.9

- lens: US6043939A/table-9
- source: US6043939A
- example: Table 9, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.83 to 87.05
- f_number: 5.7 to 9.9
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 9
elements and 4 aspheric surfaces. The focal length is 23.83 to 87.05 mm at f/5.7 to 9.9, with a half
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

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 23.83 | 5.7 | 35 | 3 | 6.61 | 5.160678 |
| 2 | 87.05 | 9.9 | not given | 10.1 | 1.6 | 51.425937 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.717 | 1 | 1.834 / 23.3 | element 1 |
| 2 | 246.598 | 0.63 | air |  |
| 3 | -34.25 | 2.5 | 1.834 / 32.8 | element 2 |
| 4 | 19.452 | 0.1 | air |  |
| 5 | 10.588 | 1.89 | 1.49 / 65.4 | element 3 |
| 6 | 167.307 | d6 | air |  |
| 7 | infinity | 1.91 | air | stop |
| 8 | -7.153 | 1 | 1.73516 / 54.5 | element 4 |
| 9 | -10.548 | 0.1 | air |  |
| 10 | 12.048 | 2.38 | 1.49 / 65.4 | element 5 |
| 11 | -21.995 | 0.1 | air |  |
| 12 | 120.864 | 1 | 1.834 / 26 | element 6 |
| 13 | 15.714 | 0.18 | air |  |
| 14 | 20.456 | 2.17 | 1.63071 / 34.9 | element 7, asphere |
| 15 | -13.215 | d15 | air | asphere |
| 16 | -10.978 | 2 | 1.49588 / 65.2 | element 8, asphere |
| 17 | -13.22 | 2.66 | air | asphere |
| 18 | -8.278 | 1.3 | 1.65095 / 59 | element 9 |
| 19 | -2975.852 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.0310814 | -7.439525E-05 | -7.309457E-07 | -1.066711E-08 | -8.273085E-11 |
| 15 | -1.0216163 | 1.339037E-04 | 5.987307E-07 | 8.316756E-09 | 8.501584E-11 |
| 16 | -2.7491174 | 1.024361E-04 | 1.383846E-06 | 1.076929E-08 | 1.913501E-10 |
| 17 | 0.35774 | 1.406197E-05 | -8.046605E-07 | 2.367099E-09 | 2.4098E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.83 | mm | 0.0953 | printed | lens table of Table 9 in text.md |
| f_2 | focal length | position 2 | 87.05 | mm | 0.348 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
