# Zoom lens, 15 elements, 22.5 to 312 mm, f/4.1 to 5.8

- lens: US5973854A/embodiment-6
- source: US5973854A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 312
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 15 elements and 3
aspheric surfaces. The focal length is 22.5 to 312 mm at f/4.1 to 5.8. The table gives 3 positions.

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
| 1 | 22.5 | 4.1 | not given | 0.899 | 27.519 | 4.398 | 5 | 32.651706 |
| 2 | 85 | 5.5 | not given | 33.934 | 14.252 | 1.437 | 17.988 | 53.651861 |
| 3 | 312 | 5.8 | not given | 60.018 | 0.7 | 0.198 | 16.292 | 63.652436 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.253 | 1.6 | 1.834 / 37.05 | element 1 |
| 2 | 53.919 | 7.5 | 1.4931 / 83.58 | element 2 |
| 3 | -1140.485 | 0.1 | air |  |
| 4 | 53.626 | 6.2 | 1.4931 / 83.58 | element 3 |
| 5 | 415.515 | d5 | air |  |
| 6 | 89.213 | 1 | 1.8042 / 46.5 | element 4, asphere |
| 7 | 16.009 | 6.93 | air |  |
| 8 | -40.001 | 1 | 1.7545 / 51.57 | element 5 |
| 9 | 50.505 | 0.1 | air |  |
| 10 | 30.758 | 3.44 | 1.75 / 25.14 | element 6 |
| 11 | -30.7 | 1.1 | air |  |
| 12 | -20.939 | 1 | 1.7545 / 51.57 | element 7 |
| 13 | -1283.532 | d13 | air | stop |
| 14 | infinity | 0.1 | air |  |
| 15 | 19.662 | 4.1 | 1.48749 / 70.44 | element 8 |
| 16 | -55.35 | 0.1 | air |  |
| 17 | 21.253 | 3.527 | 1.48749 / 70.44 | element 9 |
| 18 | 369.133 | 1.546 | air |  |
| 19 | -31.623 | 1 | 1.80741 / 31.59 | element 10 |
| 20 | 45.095 | d20 | air |  |
| 21 | 21.838 | 3.93 | 1.51823 / 58.96 | element 11 |
| 22 | -37.98 | 0.1 | air |  |
| 23 | -908.612 | 2.04 | 1.75 / 25.14 | element 12 |
| 24 | -40.9 | 1.5 | air |  |
| 25 | -56.331 | 1 | 1.834 / 37.05 | element 13, asphere |
| 26 | 27.611 | 0.1 | air | asphere |
| 27 | 15.015 | 1 | 1.48749 / 70.44 | element 14 |
| 28 | 15.081 | d28 | air |  |
| 29 | 26.651 | 1.645 | 1.713 / 53.93 | element 15 |
| 30 | 32.166 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 5.2706E-06 | -2.2246E-08 | 7.1694E-10 | -9.2114E-12 | 6.6032E-14 | -2.4657E-16 | 3.7584E-19 |
| 25 | 0 | -5.6236E-06 | 8.4829E-09 | -8.7959E-09 | -8.8183E-12 | 7.9028E-13 | 2.1851E-14 | -2.7542E-16 |
| 26 | 0 | 6.9231E-05 | 2.903E-07 | -1.0139E-08 | -4.1417E-11 | 2.103E-12 | 1.631E-14 | -3.3318E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 85 | mm | 0.34 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 312 | mm | 1.25 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
