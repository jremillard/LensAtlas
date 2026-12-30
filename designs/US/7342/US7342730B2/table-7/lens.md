# Zoom lens, 12 elements, 4.16 to 32.02 mm, f/2.87 to 4.17

- lens: US7342730B2/table-7
- source: US7342730B2
- example: Table 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.16 to 32.02
- f_number: 2.87 to 4.17
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens optical system". It has 12
elements and 4 aspheric surfaces. The focal length is 4.16 to 32.02 mm at f/2.87 to 4.17. The table
gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.16 | 2.87 | not given | 1.5 | 16.704 | 1 | 3.037 | 2.325 | 1.106316 |
| 2 | 11.51 | 3.2 | not given | 15.672 | 4.673 | 4.122 | 1.97 | 7.042 | 1.104395 |
| 3 | 32.02 | 4.17 | not given | 31.65 | 1 | 1 | 18.591 | 2.329 | 1.102651 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.373 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 22.035 | 6.3 | 1.72 / 43.7 | element 2 |
| 3 | 171.286 | d3 | air |  |
| 4 | 44.699 | 0.9 | 1.883 / 41 | element 3 |
| 5 | 9.14 | 3.12 | air |  |
| 6 | 300 | 1 | 1.805 / 40.7 | element 4 |
| 7 | 7.899 | 2.63 | air | asphere |
| 8 | 15.539 | 3.17 | 1.84666 / 23.8 | element 5 |
| 9 | -21.981 | 1.46 | air |  |
| 10 | -11.663 | 0.8 | 1.83481 / 42.8 | element 6 |
| 11 | -68.219 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 8.834 | 2.76 | 1.68864 / 52.1 | element 7, asphere |
| 14 | -30.817 | 0.1 | air | asphere |
| 15 | 9.956 | 2.17 | 1.497 / 81.6 | element 8 |
| 16 | 45.581 | 1 | 1.84666 / 23.8 | element 9 |
| 17 | 6.085 | 0.89 | air |  |
| 18 | 51.343 | 1.8 | 1.48749 / 70.2 | element 10 |
| 19 | -17.886 | d19 | air |  |
| 20 | -537.71 | 1.58 | 1.51633 / 64.2 | element 11 |
| 21 | -32.645 | d21 | air | asphere |
| 22 | 12.14 | 1.93 | 1.51503 / 63 | element 12 |
| 23 | 29.136 | d23 | air |  |
| 24 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1 | -9.55241E-05 | -9.28843E-07 | 1.60397E-08 | -2.48322E-10 |
| 13 | -1 | 2.81402E-05 | -1.49134E-05 | 9.51461E-07 | -2.72534E-08 |
| 14 | -1 | 1.35614E-04 | -1.85925E-05 | 1.18108E-06 | -3.43964E-08 |
| 21 | -1 | 4.10091E-05 | 5.96478E-06 | -3.2076E-07 | 8.47638E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.16 | mm | 0.0166 | printed | lens table of Table 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1 | mm | 0.051 | printed | lens table of Table 7 in text.md |
| f_2 | focal length | position 2 | 11.51 | mm | 0.046 | printed | lens table of Table 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.1 | mm | 0.051 | printed | lens table of Table 7 in text.md |
| f_3 | focal length | position 3 | 32.02 | mm | 0.128 | printed | lens table of Table 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.1 | mm | 0.051 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
