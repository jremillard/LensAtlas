# Zoom lens, 9 elements, 38.5 to 135 mm, f/5.4 to 12.8

- lens: US6813090B2/embodiment-1-lens-table-2
- source: US6813090B2
- example: Embodiment 1 lens table 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.5 to 135
- f_number: 5.4 to 12.8
- half_field_deg: 28.9 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 38.5 to 135 mm at f/5.4 to 12.8, with a half field of 28.9 to
9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 |
|---|---|---|---|---|---|---|
| 1 | 38.5 | 5.4 | 28.9 | 2.5 | 12.61 | 8.470708 |
| 2 | 70 | 8 | 16.8 | 11.5 | 7.08 | 25.655178 |
| 3 | 135 | 12.8 | 9 | 17.45 | 3 | 60.190943 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.44 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -38.599 | 0.1 | air |  |
| 3 | 26.107 | 3.35 | 1.48 / 71.3 | element 2 |
| 4 | -74.762 | d4 | air |  |
| 5 | -17.398 | 1.5 | 1.883 / 40.8 | element 3 |
| 6 | 17.398 | 3.2 | 1.84 / 24.4 | element 4 |
| 7 | -86.119 | 0.2 | air |  |
| 8 | 14.745 | 1.5 | 1.84666 / 23.8 | element 5 |
| 9 | 9.178 | 3.82 | 1.58636 / 60.9 | element 6 |
| 10 | -16.585 | d10 | air | asphere |
| 11 | -126 | 2.3 | 1.58547 / 29.9 | element 7, asphere |
| 12 | -38.826 | 2.84 | air |  |
| 13 | -9.444 | 1.5 | 1.83012 / 43.1 | element 8 |
| 14 | 104.225 | 2.7 | 1.85 / 23.7 | element 9 |
| 15 | -59.224 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 8.8498E-05 | -4.2608E-07 | 0 |
| 11 | 0 | 1.5398E-04 | -1.0286E-06 | 1.9381E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.5 | mm | 0.154 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.48 | mm | 0.0339 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.64 | mm | 0.103 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.24 | mm | 0.241 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
