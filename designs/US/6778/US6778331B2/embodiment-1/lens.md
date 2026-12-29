# Zoom lens, 11 elements, 77.25 to 289.95 mm, f/4.6 to 6.2

- lens: US6778331B2/embodiment-1
- source: US6778331B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.25 to 289.95
- f_number: 4.6 to 6.2
- half_field_deg: 16 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 77.25 to 289.95 mm at f/4.6 to 6.2, with a half field of 16 to
4.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d20 |
|---|---|---|---|---|---|---|
| 1 | 77.25 | 4.6 | 16 | 2 | 31.23 | 56.479978 |
| 2 | 200.01 | 5.4 | 6 | 41.28 | 11.64 | 71.870565 |
| 3 | 289.95 | 6.2 | 4.2 | 47.95 | 2.5 | 85.823889 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.365 | 5.74 | 1.48749 / 70.2 | element 1 |
| 2 | -727.23 | 0.1 | air |  |
| 3 | 91.304 | 1.6 | 1.80518 / 25.4 | element 2 |
| 4 | 56.791 | 0.55 | air |  |
| 5 | 61.595 | 6.21 | 1.51633 / 64.1 | element 3 |
| 6 | 555.784 | d6 | air |  |
| 7 | -612.98 | 1.2 | 1.741 / 52.7 | element 4 |
| 8 | 20.174 | 4.58 | 1.80518 / 25.4 | element 5 |
| 9 | 56.107 | 2.87 | air |  |
| 10 | -53.265 | 1 | 1.83481 / 42.7 | element 6 |
| 11 | 386.479 | d11 | air |  |
| 12 | 31.592 | 5.4 | 1.58913 / 61.2 | element 7, asphere |
| 13 | -107.775 | 0.1 | air |  |
| 14 | 55.462 | 4.62 | 1.48749 / 70.2 | element 8 |
| 15 | -55.462 | 1 | 1.80518 / 25.4 | element 9 |
| 16 | 144.073 | 25.7 | air |  |
| 17 | 43.218 | 3.22 | 1.64769 / 33.8 | element 10 |
| 18 | -55.932 | 4.75 | air |  |
| 19 | -25.877 | 1.2 | 1.804 / 46.6 | element 11 |
| 20 | 147.884 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -3.5622E-06 | -1.1327E-09 | -1.7079E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.25 | mm | 0.309 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 56.43 | mm | 0.226 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 200.01 | mm | 0.8 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 71.79 | mm | 0.287 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 289.95 | mm | 1.16 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 85.7 | mm | 0.343 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
