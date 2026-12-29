# Zoom lens, 9 elements, 6 to 24 mm, f/2.8

- lens: US5157550A/embodiment-21
- source: US5157550A
- example: Embodiment 21, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 24
- f_number: 2.8
- half_field_deg: 35.15 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 9 elements
and 3 aspheric surfaces. The focal length is 6 to 24 mm at f/2.8, with a half field of 35.15 to 9.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.8 | 35.15 | 30.18 | 0.6 | 1 | 15.776742 |
| 2 | 12 | 2.8 | not given | 10.932 | 11.209 | 9.639 | 15.776571 |
| 3 | 24 | 2.8 | 9.1 | 2.4 | 3.875 | 25.505 | 15.776751 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.0952 | 1.2 | 1.72916 / 54.68 | element 1 |
| 2 | 13.4535 | 2.6 | air | asphere |
| 3 | 24.0199 | 5.4 | 1.80518 / 25.43 | element 2 |
| 4 | -29.8765 | 1.2 | 1.7725 / 49.66 | element 3 |
| 5 | 15.5623 | d5 | air | asphere |
| 6 | 44.8181 | 4.8 | 1.72916 / 54.68 | element 4 |
| 7 | -16.8876 | 1 | 1.80518 / 25.43 | element 5 |
| 8 | -54.3473 | d8 | air |  |
| 9 | 28.3527 | 5.2 | 1.72916 / 54.68 | element 6 |
| 10 | -19.7121 | 1 | 1.80518 / 25.43 | element 7 |
| 11 | -47.641 | d11 | air |  |
| 12 | infinity | 2.2 | air | stop |
| 13 | -4.6298 | 1 | 1.72342 / 37.95 | element 8 |
| 14 | -7.1322 | 2.0374 | 1.72916 / 54.68 | element 9 |
| 15 | -4.9321 | d15 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 5.5445E-06 | 3.516E-08 |
| 5 | 0 | -6.3693E-05 | -2.7231E-07 |
| 15 | 0 | 4.2528E-04 | 2.6975E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Embodiment 21 in text.md |
| ih_1 | image height of the chief ray, magnitude | 35.15 deg, position 1 | 4 | mm | 0.08 | printed | lens table of Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | lens table of Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
