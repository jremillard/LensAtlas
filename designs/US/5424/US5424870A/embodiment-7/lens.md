# Zoom lens, 8 elements, 36.2 to 80 mm, f/3.4 to 6.2

- lens: US5424870A/embodiment-7
- source: US5424870A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 80
- f_number: 3.4 to 6.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 8
elements and 9 aspheric surfaces. The focal length is 36.2 to 80 mm at f/3.4 to 6.2. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.4 | not given | 2.6 | 10.423 | 9.343216 |
| 2 | 55 | 4.5 | not given | 7.778 | 4.869 | 22.595265 |
| 3 | 80 | 6.2 | not given | 9.994 | 1.111 | 41.35142 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.927 | 1.5 | 1.76182 / 26.55 | element 1, asphere |
| 2 | 29.945 | 1 | air | asphere |
| 3 | 14.478 | 3.2 | 1.5168 / 64.2 | element 2 |
| 4 | 156.72 | d4 | air | asphere |
| 5 | -58.997 | 1.093 | 1.801 / 46.54 | element 3, asphere |
| 6 | 18.024 | 1.539 | air |  |
| 7 | 49.385 | 3.492 | 1.71736 / 29.42 | element 4 |
| 8 | -19.828 | 3.795 | air | asphere |
| 9 | 54.21 | 1.695 | 1.7985 / 22.6 | element 5, asphere |
| 10 | 18.871 | 1.492 | air | asphere |
| 11 | 34.429 | 3.974 | 1.51728 / 69.68 | element 6 |
| 12 | -13.173 | 0 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -19.055 | 2.699 | 1.70055 / 30.11 | element 7, asphere |
| 15 | -16.375 | 3.418 | air |  |
| 16 | -12.251 | 1.799 | 1.67 / 57.07 | element 8, asphere |
| 17 | -171.04 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.2881 | 6.9195E-05 | -2.7604E-07 | 5.2827E-10 |
| 2 | -6.0835 | 1.0663E-04 | -2.7495E-07 | 1.7747E-10 |
| 4 | 0.0165 | 1.5923E-05 | -9.5678E-08 | 8.0081E-10 |
| 5 | 2.826 | -8.3774E-05 | -1.0593E-07 | 6.9582E-09 |
| 8 | 5.1208 | 8.362E-05 | 3.802E-07 | 2.5779E-08 |
| 9 | -0.0009 | 1.0545E-05 | -5.6033E-07 | -1.3826E-09 |
| 10 | -1.72352 | 2.2675E-05 | -5.6816E-07 | -2.086E-09 |
| 14 | 0.0209 | 2.708E-05 | 3.165E-09 | -1.3524E-10 |
| 16 | -0.43073 | -1.1263E-05 | 1.0319E-09 | 4.8616E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: surface 13 is called a light restricting plate in the text.
