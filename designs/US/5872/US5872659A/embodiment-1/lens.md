# Zoom lens, 14 elements, 22.5 to 215 mm, f/4.6 to 7.2

- lens: US5872659A/embodiment-1
- source: US5872659A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 215
- f_number: 4.6 to 7.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 14 elements and 5
aspheric surfaces. The focal length is 22.5 to 215 mm at f/4.6 to 7.2. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.6 | not given | 1.5 | 18.12 | 5.2 | 6.9 | 19.06279 |
| 2 | 70 | 6.2 | not given | 21.164 | 9.035 | 0.3 | 4.2 | 43.745175 |
| 3 | 215 | 7.2 | not given | 38.275 | 0.64 | 2.3 | 1 | 67.544052 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.85 | 1.4 | 1.8335 / 21 | element 1 |
| 2 | 66.007 | 6.65 | 1.4931 / 83.58 | element 2 |
| 3 | -324.044 | 0.05 | air |  |
| 4 | 37.853 | 4.65 | 1.4931 / 83.58 | element 3 |
| 5 | 113.497 | d5 | air |  |
| 6 | 113.497 | 1 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 14.386 | 3.85 | air |  |
| 8 | -128.317 | 0.9 | 1.7725 / 49.77 | element 5 |
| 9 | 48.102 | 0.1 | air |  |
| 10 | 17.537 | 2.65 | 1.8335 / 21 | element 6 |
| 11 | 91.026 | 2.05 | air |  |
| 12 | -19.674 | 0.8 | 1.7545 / 51.57 | element 7 |
| 13 | 2814.206 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 12.833 | 5.2 | 1.4931 / 83.58 | element 8 |
| 16 | -36.119 | 0.05 | air |  |
| 17 | 16.015 | 3.2 | 1.4931 / 83.58 | element 9 |
| 18 | 45.034 | 1.5 | air |  |
| 19 | -21.406 | 0.9 | 1.834 / 37.05 | element 10, asphere |
| 20 | 52.995 | d20 | air | asphere |
| 21 | 36.567 | 3.4 | 1.48749 / 70.44 | element 11 |
| 22 | -16.529 | 0.9 | 1.8335 / 21 | element 12 |
| 23 | -19.728 | d23 | air |  |
| 24 | -292.342 | 2.6 | 1.84666 / 23.82 | element 13, asphere |
| 25 | -40.069 | 0.8 | air | asphere |
| 26 | -22.229 | 1.2 | 1.7545 / 51.57 | element 14 |
| 27 | 204.433 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 2.3261E-06 | 1.1163E-07 | -9.4297E-10 | 5.7111E-12 | -9.6401E-15 |
| 19 | 0 | -3.3561E-05 | 2.6571E-07 | 1.8814E-09 | -1.4421E-11 | -2.0564E-13 |
| 20 | 0 | 6.1248E-05 | 5.1788E-07 | 2.6805E-10 | 8.7543E-12 | 1.3816E-13 |
| 24 | 0 | -4.5735E-05 | -7.0644E-07 | -9.6104E-09 | 8.1287E-12 | -1.2447E-13 |
| 25 | 0 | -2.0677E-05 | -6.3779E-07 | -3.1028E-09 | -6.1797E-11 | 6.0736E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 215 | mm | 0.86 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the third lens unit begins with the aperture. That is the plane surface 14 of
  the table.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
