# Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.7 to 8.1

- lens: US5166828A/embodiment-4
- source: US5166828A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 101.33
- f_number: 3.7 to 8.1
- half_field_deg: 28.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
one aspheric surface. The focal length is 39.33 to 101.33 mm at f/3.7 to 8.1, with a half field of
28.8 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 39.33 | 3.7 | 28.8 | 4.977 | 11.863 | 7.224699 |
| 2 | 63.13 | 5.4 | 18.9 | 10.5 | 6.34 | 23.104913 |
| 3 | 101.33 | 8.1 | 12.05 | 14.438 | 2.402 | 48.048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.192 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 14.122 | 0.3 | air |  |
| 3 | 13.496 | 3.11 | 1.48749 / 70.2 | element 2 |
| 4 | 43.172 | d4 | air |  |
| 5 | infinity | 2.1 | air | stop |
| 6 | -13.126 | 1.2 | 1.7725 / 49.66 | element 3 |
| 7 | 25.337 | 3.4 | 1.72825 / 28.46 | element 4 |
| 8 | -14.037 | 0.15 | air |  |
| 9 | 50.643 | 2.77 | 1.51633 / 64.15 | element 5 |
| 10 | -18.866 | 1 | air | asphere |
| 11 | -12.488 | 1.2 | 1.80518 / 25.43 | element 6 |
| 12 | 68.215 | 4.93 | 1.6968 / 55.52 | element 7 |
| 13 | -12.551 | d13 | air |  |
| 14 | -34.591 | 3.21 | 1.84666 / 23.78 | element 8 |
| 15 | -18.286 | 0.5 | air |  |
| 16 | -19.854 | 1.54 | 1.7725 / 49.66 | element 9 |
| 17 | 1393.673 | 3.7 | air |  |
| 18 | -22.077 | 1.85 | 1.7725 / 49.66 | element 10 |
| 19 | -93.899 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 7.4033E-05 | 2.2319E-07 | 8.1507E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.22 | mm | 0.0289 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 63.13 | mm | 0.253 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.11 | mm | 0.0924 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.05 | mm | 0.192 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
