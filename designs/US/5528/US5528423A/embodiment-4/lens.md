# Zoom lens, 16 elements, 24.7 to 82.5 mm, f/3.6 to 4.6

- lens: US5528423A/embodiment-4
- source: US5528423A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 82.5
- f_number: 3.6 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Inner focusing zoom lens system". It has 16
elements and one aspheric surface. The focal length is 24.7 to 82.5 mm at f/3.6 to 4.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d16 | d25 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.6 | not given | 1.7 | 11.906 | 5.5 | 37.865852 |
| 2 | 50 | 4.3 | not given | 18.666 | 4.669 | 1.9 | 53.20234 |
| 3 | 82.5 | 4.6 | not given | 29.33 | 0.8 | 0.9 | 65.570487 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.032 | 2 | 1.8335 / 21 | element 1 |
| 2 | 86.957 | 5.2 | 1.618 / 63.39 | element 2 |
| 3 | 9763.718 | 0.1 | air |  |
| 4 | 46.687 | 5.4 | 1.6968 / 56.47 | element 3 |
| 5 | 127.681 | d5 | air |  |
| 6 | 53.619 | 1.2 | 1.878 / 38.14 | element 4 |
| 7 | 14.156 | 4.2 | air |  |
| 8 | -4745.859 | 1.2 | 1.878 / 38.14 | element 5 |
| 9 | 63.162 | 1.9 | air |  |
| 10 | -37.678 | 2.2 | 1.8335 / 21 | element 6 |
| 11 | -20.408 | 1.1 | 1.7545 / 51.57 | element 7 |
| 12 | 167.378 | 0.2 | air |  |
| 13 | 40.426 | 2.4 | 1.75 / 25.14 | element 8 |
| 14 | -113.355 | 1.7 | air |  |
| 15 | -21.876 | 1.1 | 1.7545 / 51.57 | element 9 |
| 16 | -33.148 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 37.574 | 3 | 1.51728 / 69.68 | element 10 |
| 19 | -73.279 | 0.12 | air |  |
| 20 | 36.48 | 2.8 | 1.691 / 54.75 | element 11 |
| 21 | 83.717 | 1.4 | air |  |
| 22 | 79.292 | 1.8 | 1.713 / 53.93 | element 12 |
| 23 | 866.686 | 2.2 | air |  |
| 24 | -26.948 | 1.3 | 1.84666 / 23.82 | element 13 |
| 25 | -67.63 | d25 | air |  |
| 26 | 32.551 | 5.1 | 1.5168 / 64.2 | element 14 |
| 27 | -30.342 | 4 | air |  |
| 28 | 1085.529 | 1.2 | 1.80741 / 31.59 | element 15, asphere |
| 29 | 39.413 | 2.5 | air |  |
| 30 | 349.868 | 2.5 | 1.618 / 63.39 | element 16 |
| 31 | -97.537 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 28 | 0 | -3.2952935E-05 | -5.8537869E-08 | -3.6719645E-11 | -1.4027703E-12 | 9.0905939E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
