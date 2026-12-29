# Zoom lens, 15 elements, 22.5 to 215 mm, f/4.1 to 5.8

- lens: US5973854A/embodiment-3
- source: US5973854A
- example: Embodiment 3, in text.md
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
| 1 | 22.5 | 4.1 | not given | 0.899 | 21.445 | 4.398 | 5 | 29.046348 |
| 2 | 68.2 | 5.5 | not given | 22.118 | 10.154 | 1.437 | 16.012 | 50.039169 |
| 3 | 215 | 5.8 | not given | 50.328 | 0.7 | 0.198 | 10.219 | 60.027014 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.602 | 1.8 | 1.834 / 37.05 | element 1 |
| 2 | 53.2 | 6.7 | 1.4931 / 83.58 | element 2 |
| 3 | -377.293 | 0.1 | air |  |
| 4 | 47.435 | 5.4 | 1.4931 / 83.58 | element 3 |
| 5 | 289.611 | d5 | air |  |
| 6 | 83.877 | 1 | 1.6172 / 54 | element 4, asphere |
| 7 | 14.998 | 6.93 | air |  |
| 8 | -35.169 | 1 | 1.7545 / 51.57 | element 5 |
| 9 | 43.882 | 0.1 | air |  |
| 10 | 27.783 | 3.44 | 1.75 / 25.14 | element 6 |
| 11 | -32.7 | 0.94 | air |  |
| 12 | -20.723 | 1 | 1.7545 / 51.57 | element 7 |
| 13 | 241.171 | d13 | air | stop |
| 14 | infinity | 0.1 | air |  |
| 15 | 21.489 | 2.927 | 1.48749 / 70.44 | element 8 |
| 16 | -64.867 | 0.1 | air |  |
| 17 | 21.54 | 3.527 | 1.48749 / 70.44 | element 9 |
| 18 | -66.531 | 1.546 | air |  |
| 19 | -28.061 | 1 | 1.80741 / 31.59 | element 10 |
| 20 | 62.424 | d20 | air |  |
| 21 | 22.465 | 3.93 | 1.50378 / 66.89 | element 11 |
| 22 | -30.496 | 0.1 | air |  |
| 23 | -50.942 | 2.04 | 1.7985 / 22.6 | element 12 |
| 24 | -30.153 | 1.5 | air |  |
| 25 | -48.453 | 1 | 1.77551 / 37.9 | element 13, asphere |
| 26 | 38.014 | 0.1 | air | asphere |
| 27 | 14.831 | 1 | 1.48749 / 70.44 | element 14 |
| 28 | 13.819 | d28 | air |  |
| 29 | 26.798 | 1.65 | 1.7545 / 51.57 | element 15 |
| 30 | 34.248 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 6.863E-06 | -3.55E-08 | 7.3388E-10 | -8.4946E-12 | 6.4156E-14 | -2.4657E-16 | 3.7584E-19 |
| 25 | 0 | -8.3708E-06 | 1.4399E-09 | -8.8323E-09 | -7.2662E-12 | 8.0843E-13 | 2.1851E-14 | -2.7542E-16 |
| 26 | 0 | 6.7745E-05 | 2.8307E-07 | -1.0127E-08 | -4.1213E-11 | 2.1062E-12 | 1.631E-14 | -3.3318E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 68.2 | mm | 0.273 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 215 | mm | 0.86 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
