# Zoom lens, 9 elements, 38.95 to 197.28 mm, f/6 to 12.8

- lens: US6958866B2/embodiment-1
- source: US6958866B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.95 to 197.28
- f_number: 6 to 12.8
- half_field_deg: 28.3 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 38.95 to 197.28 mm at f/6 to 12.8, with a half field of 28.3
to 6.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 38.95 | 6 | 28.3 | 3.11 | 17.87 | 8.551753 |
| 2 | 108.21 | 9.9 | 11.3 | 17.36 | 8.71 | 45.185094 |
| 3 | 197.28 | 12.8 | 6.3 | 27.82 | 4.53 | 81.340137 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.082 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -41.448 | 0.1 | air |  |
| 3 | 32.756 | 2.99 | 1.497 / 81.6 | element 2 |
| 4 | -102.288 | d4 | air |  |
| 5 | -15.383 | 1.1 | 1.804 / 46.6 | element 3 |
| 6 | 10.466 | 4.02 | 1.84666 / 23.8 | element 4 |
| 7 | -68.244 | 0.1 | air |  |
| 8 | 54.563 | 0.8 | 1.84666 / 23.8 | element 5 |
| 9 | 9.932 | 3.99 | 1.58913 / 61.2 | element 6 |
| 10 | -19.332 | 1 | air |  |
| 11 | 83.995 | 3.12 | 1.58913 / 61.2 | element 7 |
| 12 | -24.572 | d12 | air | asphere |
| 13 | -57.726 | 3.6 | 1.84666 / 23.8 | element 8, asphere |
| 14 | -25.834 | 2.23 | air | asphere |
| 15 | -10.967 | 2 | 1.7725 / 49.6 | element 9 |
| 16 | 195.313 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.9116E-05 | -5.6216E-07 | 0 |
| 13 | 0 | -2.2984E-05 | -1.218E-06 | 1.8278E-08 |
| 14 | 0 | -1.0139E-04 | -1.1224E-06 | 1.0207E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.95 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.53 | mm | 0.0341 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 108.21 | mm | 0.433 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.09 | mm | 0.18 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 197.28 | mm | 0.789 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.09 | mm | 0.324 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
