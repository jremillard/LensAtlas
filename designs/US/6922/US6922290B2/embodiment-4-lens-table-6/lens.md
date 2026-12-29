# Zoom lens, 7 elements, 39 to 145 mm, f/5.6 to 13.4

- lens: US6922290B2/embodiment-4-lens-table-6
- source: US6922290B2
- example: Embodiment 4 lens table 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 145
- f_number: 5.6 to 13.4
- half_field_deg: 28.4 to 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 7 elements and one
aspheric surface. The focal length is 39 to 145 mm at f/5.6 to 13.4, with a half field of 28.4 to
8.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39 | 5.6 | 28.4 | 15.08 | 8.443046 |
| 2 | 70 | 8 | 17 | 7.73 | 33.841485 |
| 3 | 145 | 13.4 | 8.5 | 2.94 | 95.314193 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.753 | 2.3 | 1.51171 / 54.5 | element 1 |
| 2 | 120.23 | 1.35 | air |  |
| 3 | -17.654 | 3 | 1.82358 / 41.1 | element 2 |
| 4 | -146.581 | 2.03 | air |  |
| 5 | 145.186 | 2.8 | 1.48749 / 70.2 | element 3 |
| 6 | -17.812 | 1.52 | air |  |
| 7 | 54.663 | 3.26 | 1.5012 / 58.1 | element 4 |
| 8 | -11.122 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | -19.124 | d9 | air |  |
| 10 | -45.598 | 2.53 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -27.307 | 5.05 | air |  |
| 12 | -10.204 | 1.4 | 1.69 / 56.2 | element 7 |
| 13 | -52.174 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 6.296E-05 | 2.3445E-07 | 3E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 4 lens table 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.45 | mm | 0.0338 | printed | lens table of Embodiment 4 lens table 6 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 4 lens table 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.9 | mm | 0.136 | printed | lens table of Embodiment 4 lens table 6 in text.md |
| f_3 | focal length | position 3 | 145 | mm | 0.58 | printed | lens table of Embodiment 4 lens table 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 95.47 | mm | 0.382 | printed | lens table of Embodiment 4 lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
