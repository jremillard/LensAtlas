# Zoom lens, 14 elements, 102.5 to 292 mm, f/6.2 to 4.7

- lens: US5973836A/embodiment-2
- source: US5973836A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 102.5 to 292
- f_number: 6.2 to 4.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system having an optical system shake
compensating function". It has 14 elements and 2 aspheric surfaces. The focal length is 102.5 to 292
mm at f/6.2 to 4.7. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 102.5 | 6.2 | not given | 4.475 | 27.726 | 24.762 | 38.157651 |
| 2 | 292 | 4.7 | not given | 56.3 | 0.5 | 0.999 | 86.345409 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.431 | 2.5 | 1.84666 / 23.83 | element 1 |
| 2 | 67.342 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 67.342 | 6.49 | 1.5168 / 64.2 | element 3 |
| 4 | -391.725 | 0.2 | air |  |
| 5 | 69.035 | 4.6 | 1.51823 / 58.96 | element 4 |
| 6 | 196.318 | d6 | air |  |
| 7 | -54.803 | 1.6 | 1.713 / 53.93 | element 5 |
| 8 | 49.655 | 3.85 | air |  |
| 9 | 625.223 | 3 | 1.7552 / 27.51 | element 6 |
| 10 | -65.24 | 0.6 | air | asphere |
| 11 | 120.803 | 1.517 | 1.51728 / 69.43 | element 7, asphere |
| 12 | 345.996 | d12 | air |  |
| 13 | infinity | 1.8 | air | stop |
| 14 | 101.67 | 1.7 | 1.84666 / 23.83 | element 8 |
| 15 | 36.364 | 3.06 | air |  |
| 16 | 53.454 | 3.6 | 1.5168 / 64.2 | element 9 |
| 17 | -85.227 | 0.5 | air |  |
| 18 | 63.24 | 4.8 | 1.5168 / 64.2 | element 10 |
| 19 | -44.146 | d19 | air |  |
| 20 | -543.709 | 1.7 | 1.7545 / 51.57 | element 11 |
| 21 | 38.363 | 1.95 | air |  |
| 22 | -131.977 | 3.59 | 1.67339 / 29.25 | element 12 |
| 23 | -21.846 | 0.01 | 1.514 / 42.83 | element 13 |
| 24 | -21.846 | 1.7 | 1.7545 / 51.57 | element 14 |
| 25 | -412.055 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 10 | 0 | -3.3318E-06 |
| 11 | 0 | -4.4033E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 292 | mm | 1.17 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
