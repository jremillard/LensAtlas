# Zoom lens, 8 elements, 85.75 to 80.13 mm, f/2.9 to 3

- lens: US6552857B2/embodiment-15-lens-table-20
- source: US6552857B2
- example: Embodiment 15 lens table 20, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 85.75 to 80.13
- f_number: 2.9 to 3
- half_field_deg: 14 to 14.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Soft-focus lens system". It has 8 elements and
one aspheric surface. The focal length is 85.75 to 80.13 mm at f/2.9 to 3, with a half field of 14
to 14.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 85.75 | 2.9 | 14 | 13.95 | 11.73 | 3.24 | 39.012353 |
| 2 | 85.45 | 2.9 | 14.11 | 13.95 | 1 | 5.26 | 47.727558 |
| 3 | 80.13 | 3 | 14.96 | 3.58 | 14.9 | 3.24 | 38.997404 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.939 | 5.29 | 1.618 / 63.4 | element 1 |
| 2 | -721.111 | 0.07 | air |  |
| 3 | 50.771 | 3.46 | 1.58913 / 61.2 | element 2 |
| 4 | 96.679 | 5.27 | air |  |
| 5 | -206.108 | 1.4 | 1.7847 / 26.2 | element 3 |
| 6 | 110.691 | d6 | air |  |
| 7 | -39.98 | 1.03 | 1.57099 / 50.8 | element 4 |
| 8 | 38.648 | 3.17 | air | asphere |
| 9 | -132.881 | 2.4 | 1.7725 / 49.6 | element 5 |
| 10 | -47.202 | 0.07 | air |  |
| 11 | 46.518 | 6.21 | 1.5924 / 68.3 | element 6 |
| 12 | -49.221 | d12 | air |  |
| 13 | -79.215 | 4.49 | 1.7725 / 49.6 | element 7 |
| 14 | -31.23 | d14 | air |  |
| 15 | -26.427 | 1.17 | 1.66672 / 48.3 | element 8 |
| 16 | -372.198 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.7132E-06 | 9.1467E-10 | 9.6849E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85.75 | mm | 0.343 | printed | lens table of Embodiment 15 lens table 20 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 15 lens table 20 in text.md |
| f_2 | focal length | position 2 | 85.45 | mm | 0.342 | printed | lens table of Embodiment 15 lens table 20 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.71 | mm | 0.191 | printed | lens table of Embodiment 15 lens table 20 in text.md |
| f_3 | focal length | position 3 | 80.13 | mm | 0.321 | printed | lens table of Embodiment 15 lens table 20 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39 | mm | 0.156 | printed | lens table of Embodiment 15 lens table 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
