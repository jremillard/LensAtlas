# Zoom lens, 16 elements, 97 to 41 mm, f/3

- lens: US6028715A/embodiment-3
- source: US6028715A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 97 to 41
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Variable magnification optical system". It has 16
elements and one aspheric surface. The focal length is 97 to 41 mm at f/3. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 97 | 3 | not given | 58.457 | 3.354 | 6 | 5.61746 |
| 2 | 60.5 | 3 | not given | 29.776 | 33.511 | 4.523 | 5.617627 |
| 3 | 41 | 3 | not given | 1.2 | 64.691 | 1.919 | 5.618031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 252.054 | 4 | 1.80518 / 25.46 | element 1 |
| 2 | 117.588 | 8.8 | 1.62041 / 60.34 | element 2 |
| 3 | -1762.767 | 0.3 | air |  |
| 4 | 118.022 | 5 | 1.62041 / 60.34 | element 3 |
| 5 | 360.194 | d5 | air |  |
| 6 | 102.464 | 2.5 | 1.497 / 81.61 | element 4 |
| 7 | 27.114 | 15.5 | air |  |
| 8 | -122.81 | 2 | 1.497 / 81.61 | element 5 |
| 9 | 56.749 | 0.3 | air |  |
| 10 | 39.855 | 4 | 1.7495 / 35.04 | element 6 |
| 11 | 76.034 | d11 | air |  |
| 12 | -71.613 | 1.5 | 1.497 / 81.61 | element 7 |
| 13 | 45.146 | 3 | air |  |
| 14 | 45.905 | 3 | 1.7495 / 35.04 | element 8 |
| 15 | 67.478 | d15 | air |  |
| 16 | 114.769 | 4 | 1.4914 / 57.82 | element 9 |
| 17 | -61 | 0.3 | air | asphere |
| 18 | infinity | 0 | air | stop |
| 19 | 44.737 | 6 | 1.62041 / 60.34 | element 10 |
| 20 | -60.414 | 1.5 | 1.70154 / 41.15 | element 11 |
| 21 | 95.241 | 0.3 | air |  |
| 22 | 33.018 | 1.7 | 1.5168 / 64.2 | element 12 |
| 23 | 27.52 | 58 | air |  |
| 24 | 616.333 | 10.3 | 1.497 / 81.61 | element 13 |
| 25 | -39.35 | 1.5 | air |  |
| 26 | -38.959 | 2.8 | 1.7495 / 35.04 | element 14 |
| 27 | -92.977 | 0.3 | air |  |
| 28 | 2570.562 | 6 | 1.497 / 81.61 | element 15 |
| 29 | -103.86 | 0.3 | air |  |
| 30 | 145.463 | 5.5 | 1.497 / 81.61 | element 16 |
| 31 | -247.352 | 5 | air |  |
| 32 | infinity | 105.5 | 1.5168 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | 3.9481E-07 | 1.3982E-10 | 4.3892E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 97 | mm | 0.388 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.618 | mm | 0.0485 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.618 | mm | 0.0302 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 41 | mm | 0.164 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.618 | mm | 0.0225 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
