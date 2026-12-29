# Zoom lens, 15 elements, 22.5 to 215 mm, f/4.1 to 5.8

- lens: US5973854A/embodiment-1
- source: US5973854A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 215
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 15 elements and 3
aspheric surfaces. The focal length is 22.5 to 215 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.1 | not given | 0.899 | 22.318 | 4.85 | 5 | 29.473887 |
| 2 | 68.2 | 5.5 | not given | 20.582 | 10.118 | 1.282 | 16.33 | 50.465677 |
| 3 | 215 | 5.8 | not given | 50.854 | 0.7 | 0.097 | 10.897 | 60.463968 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.21 | 1.8 | 1.834 / 37.05 | element 1 |
| 2 | 52.805 | 6.3 | 1.4931 / 83.58 | element 2 |
| 3 | -477.101 | 0.1 | air |  |
| 4 | 48.573 | 5.34 | 1.4931 / 83.58 | element 3 |
| 5 | 399.715 | d5 | air |  |
| 6 | 81.522 | 1 | 1.6172 / 54 | element 4, asphere |
| 7 | 15.45 | 6.63 | air |  |
| 8 | -36.156 | 1 | 1.7545 / 51.57 | element 5 |
| 9 | 53.164 | 0.1 | air |  |
| 10 | 28.759 | 3.51 | 1.75 / 25.14 | element 6 |
| 11 | -35.866 | 1.12 | air |  |
| 12 | -21.249 | 1 | 1.7545 / 51.57 | element 7 |
| 13 | 177.471 | d13 | air | stop |
| 14 | infinity | 0.1 | air |  |
| 15 | 21.882 | 3.18 | 1.48749 / 70.44 | element 8 |
| 16 | -49.561 | 0.1 | air |  |
| 17 | 20.637 | 3.24 | 1.48749 / 70.44 | element 9 |
| 18 | -93.046 | 1.64 | air |  |
| 19 | -30.313 | 1 | 1.80741 / 31.59 | element 10 |
| 20 | 51.204 | d20 | air |  |
| 21 | 22.596 | 3.66 | 1.50378 / 66.89 | element 11 |
| 22 | -32.66 | 0.1 | air |  |
| 23 | -62.642 | 2.41 | 1.7985 / 22.6 | element 12 |
| 24 | -29.155 | 0.27 | air |  |
| 25 | -77.59 | 1 | 1.77551 / 37.9 | element 13, asphere |
| 26 | 28.487 | 0.1 | air | asphere |
| 27 | 13.35 | 1 | 1.48749 / 70.44 | element 14 |
| 28 | 12.791 | d28 | air |  |
| 29 | 22.703 | 1.51 | 1.7545 / 51.57 | element 15 |
| 30 | 24.86 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 6.766E-06 | -3.8916E-08 | 8.0677E-10 | -9.0846E-12 | 6.6876E-14 | -2.5054E-16 | 3.7459E-19 |
| 25 | 0 | -7.0854E-06 | -1.4836E-08 | -8.3912E-09 | -9.7479E-12 | 8.5091E-13 | 2.1704E-14 | -2.7577E-16 |
| 26 | 0 | 6.57E-05 | 2.9621E-07 | -1.1288E-08 | -3.1721E-11 | 2.2661E-12 | 1.7391E-14 | -3.6261E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 68.2 | mm | 0.273 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 215 | mm | 0.86 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
