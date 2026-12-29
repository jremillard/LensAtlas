# Zoom lens, 12 elements, 28.977 to 135.255 mm, f/4.75 to 7.15

- lens: US6433938B1/embodiment-8
- source: US6433938B1
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.977 to 135.255
- f_number: 4.75 to 7.15
- half_field_deg: 38.25 to 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
one aspheric surface. The focal length is 28.977 to 135.255 mm at f/4.75 to 7.15, with a half field
of 38.25 to 8.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 28.977 | 4.752 | 38.25 | 0.9 | 17.369 | 6.776 | 41.286547 |
| 2 | 62.311 | 5.991 | 18.45 | 14.473 | 8.602 | 3.232 | 57.26801 |
| 3 | 135.255 | 7.15 | 8.7 | 26.496 | 0.752 | 0.982 | 71.18029 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.238 | 2.7 | 1.80518 / 25.42 | element 1 |
| 2 | 45.584 | 7 | 1.48749 / 70.23 | element 2 |
| 3 | -375.873 | 0.2 | air |  |
| 4 | 38.916 | 4.8 | 1.65844 / 50.88 | element 3 |
| 5 | 179.245 | d5 | air |  |
| 6 | 384.333 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 14.647 | 4.3 | air |  |
| 8 | -85.111 | 1.55 | 1.72916 / 54.68 | element 5 |
| 9 | 25.952 | 0.15 | air |  |
| 10 | 21.031 | 3.45 | 1.84666 / 23.78 | element 6 |
| 11 | -390.555 | 0.9 | air |  |
| 12 | -41.249 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | -1572.096 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 22.662 | 2.8 | 1.48749 / 70.23 | element 8 |
| 16 | -68.646 | 0.2 | air |  |
| 17 | 32.666 | 2.8 | 1.48749 / 70.23 | element 9 |
| 18 | -1735.26 | 0.8 | air |  |
| 19 | -28.112 | 1.54 | 1.80809 / 22.76 | element 10 |
| 20 | -83.49 | d20 | air |  |
| 21 | 35.586 | 5 | 1.51633 / 64.14 | element 11 |
| 22 | -29.673 | 4.045 | air |  |
| 23 | -103.663 | 1.7 | 1.7859 / 44.2 | element 12, asphere |
| 24 | 60.309 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | -4.5761E-05 | -9.7111E-08 | -4.845E-12 | 1.7769E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.977 | mm | 0.116 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.289 | mm | 0.165 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 62.311 | mm | 0.249 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.273 | mm | 0.229 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 135.255 | mm | 0.541 | printed | lens table of Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.177 | mm | 0.285 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
