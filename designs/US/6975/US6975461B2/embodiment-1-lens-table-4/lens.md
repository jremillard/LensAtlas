# Zoom lens, 9 elements, 8 to 38 mm, f/2.8 to 5.1

- lens: US6975461B2/embodiment-1-lens-table-4
- source: US6975461B2
- example: Embodiment 1 lens table 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 38
- f_number: 2.8 to 5.1
- half_field_deg: 31.8 to 6.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 8 to 38 mm at f/2.8 to 5.1, with a half field of 31.8 to 6.9
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.8 | 31.8 | 0.6 | 24.57 | 7.99 | 2.19 | 0.79004 |
| 2 | 18 | 3.6 | 14.1 | 8.42 | 12.39 | 13.18 | 2.07 | 0.791193 |
| 3 | 38 | 5.1 | 6.9 | 11.7 | 2.91 | 22.82 | 2.91 | 0.793254 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.892 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 18.261 | 3.56 | 1.6968 / 55.5 | element 2 |
| 3 | -13736.76 | d3 | air |  |
| 4 | 118.738 | 0.9 | 1.83481 / 42.7 | element 3 |
| 5 | 8.156 | 3.22 | air |  |
| 6 | -17.371 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 83.152 | 0.87 | air |  |
| 8 | 23.245 | 2.4 | 1.78472 / 25.7 | element 5 |
| 9 | -45.905 | d9 | air |  |
| 10 | 16.092 | 2.65 | 1.58913 / 61.2 | element 6, asphere |
| 11 | -41.127 | 0.1 | air |  |
| 12 | 9.34 | 3.47 | 1.48749 / 70.2 | element 7 |
| 13 | -49.448 | 0.1 | air |  |
| 14 | 16.243 | 2.5 | 1.84666 / 23.8 | element 8 |
| 15 | 5.445 | d15 | air |  |
| 16 | 24.474 | 3.2 | 1.58913 / 61.2 | element 9 |
| 17 | -46.889 | d17 | air |  |
| 18 | infinity | 1.6 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.3564E-04 | -5.1381E-07 | -2.3738E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_3 | focal length | position 3 | 38 | mm | 0.152 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
