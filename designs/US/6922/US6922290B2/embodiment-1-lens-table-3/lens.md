# Zoom lens, 6 elements, 39 to 140 mm, f/5.6 to 13.4

- lens: US6922290B2/embodiment-1-lens-table-3
- source: US6922290B2
- example: Embodiment 1 lens table 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 140
- f_number: 5.6 to 13.4
- half_field_deg: 28.4 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 39 to 140 mm at f/5.6 to 13.4, with a half field of 28.4 to
8.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39 | 5.6 | 28.4 | 13.27 | 9.447117 |
| 2 | 70 | 8 | 16.9 | 6.61 | 34.040352 |
| 3 | 140 | 13.4 | 8.8 | 2.43 | 89.409034 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.55 | 2.61 | 1.51823 / 59 | element 1 |
| 2 | 500.446 | 0.95 | air |  |
| 3 | -21.228 | 3 | 1.83481 / 42.7 | element 2 |
| 4 | 37.767 | 1 | air |  |
| 5 | 26.079 | 3.25 | 1.48749 / 70.2 | element 3 |
| 6 | -26.079 | 3.4 | air |  |
| 7 | 53.606 | 2.86 | 1.58636 / 60.9 | element 4 |
| 8 | -25.651 | d8 | air | asphere |
| 9 | -132.202 | 2.5 | 1.58547 / 29.9 | element 5, asphere |
| 10 | -34.546 | 4.57 | air |  |
| 11 | -10.26 | 1.4 | 1.7725 / 49.6 | element 6 |
| 12 | -61.852 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 2.6623E-05 | 1.6867E-07 | 0 |
| 9 | 0 | 7.1506E-05 | 3.7622E-07 | 1E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.44 | mm | 0.0378 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.01 | mm | 0.136 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.47 | mm | 0.358 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
