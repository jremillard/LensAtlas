# Zoom lens, 5 elements, 28.57 to 58.23 mm, f/4.65 to 9.48

- lens: US6333824B1/embodiment-4
- source: US6333824B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.57 to 58.23
- f_number: 4.65 to 9.48
- half_field_deg: 30.62 to 16.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system consisting of two lens
units". It has 5 elements and 4 aspheric surfaces. The focal length is 28.57 to 58.23 mm at f/4.65
to 9.48, with a half field of 30.62 to 16.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 28.57 | 4.65 | 30.62 | 7.93465 | 7.969694 |
| 2 | 41 | 6.67 | 22.75 | 4.28474 | 19.820842 |
| 3 | 58.23 | 9.48 | 16.53 | 1.8 | 36.262939 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -190.8897 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 63.1487 | 0.3 | air |  |
| 3 | 17.9869 | 1.5 | 1.58423 / 30.49 | element 2, asphere |
| 4 | 17.1695 | 3.3271 | air | asphere |
| 5 | 59.9109 | 2.8 | 1.51633 / 64.14 | element 3 |
| 6 | -8.8811 | 0.8 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -21.6604 | 1.7622 | 1.49241 / 57.66 | element 4, asphere |
| 9 | -18.232 | 5.0452 | air | asphere |
| 10 | -7.6377 | 1.2 | 1.72916 / 54.68 | element 5 |
| 11 | -21.9051 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.4446E-04 | -7.7971E-06 | -5.1405E-08 | 3.8317E-12 |
| 4 | 0 | 3.476E-05 | -5.5561E-06 | 1.5844E-07 | 1.7468E-11 |
| 8 | 0 | 1.4524E-04 | 3.788E-06 | -1.5476E-07 | 2.0038E-10 |
| 9 | 0 | -2.7151E-05 | 2.9751E-06 | -1.4428E-07 | -6.5743E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.57 | mm | 0.114 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.96977 | mm | 0.0319 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 41 | mm | 0.164 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.82084 | mm | 0.0793 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 58.23 | mm | 0.233 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.26252 | mm | 0.145 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
