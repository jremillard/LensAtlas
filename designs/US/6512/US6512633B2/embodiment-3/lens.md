# Camera lens, 15 elements, 235 mm, f/2.88

- lens: US6512633B2/embodiment-3
- source: US6512633B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 235
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., LTD from the patent "Optical system for compensation of image shake".
It has 15 elements and 2 aspheric surfaces. The focal length is 235 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.733 | 12.746 | 1.4952 / 79.74 | element 1 |
| 2 | -269.652 | 0.335 | air |  |
| 3 | 88.135 | 11.551 | 1.4952 / 79.74 | element 2 |
| 4 | -1107.432 | 2.007 | air |  |
| 5 | -349.051 | 2.947 | 1.6942 / 39.56 | element 3 |
| 6 | 111.117 | 62.136 | air |  |
| 7 | -144.374 | 1.992 | 1.65446 / 33.86 | element 4 |
| 8 | -270.676 | 1.075 | air |  |
| 9 | 74.63 | 3.186 | 1.60331 / 60.74 | element 5 |
| 10 | 267.072 | 2.39 | air |  |
| 11 | -398.1 | 5.178 | 1.71736 / 29.42 | element 6 |
| 12 | -43.343 | 1.474 | 1.60311 / 60.74 | element 7 |
| 13 | 119.473 | 2.509 | air |  |
| 14 | -102.517 | 1.354 | 1.67 / 57.07 | element 8 |
| 15 | 57.623 | 16.33 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 151.451 | 2.5 | 1.6968 / 56.47 | element 9 |
| 18 | -125.307 | 2 | air |  |
| 19 | 42.511 | 9 | 1.5817 / 69.75 | element 10 |
| 20 | -52.83 | 1.2 | 1.80741 / 31.59 | element 11 |
| 21 | -179.694 | 1.144 | air | asphere |
| 22 | 96.194 | 2 | 1.7725 / 49.77 | element 12, asphere |
| 23 | 30.278 | 4.441 | air |  |
| 24 | 44.957 | 2 | 1.6968 / 56.47 | element 13 |
| 25 | 40.714 | 0.1 | air |  |
| 26 | 40.714 | 4.5 | 1.71736 / 29.42 | element 14 |
| 27 | 49.778 | 3 | air |  |
| 28 | -47.43 | 2 | 1.7106 / 43.25 | element 15 |
| 29 | -41.828 | 7.392 | air |  |
| 30 | infinity | 1.434 | 1.5168 / 64.2 |  |
| 31 | infinity | 53.576561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 21 | 0 | 8.92E-07 | -9.5405E-10 |
| 22 | 0 | 1.258E-06 | -7.9657E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 235 | mm | 0.94 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10, 15 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
