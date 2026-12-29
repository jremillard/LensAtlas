# Zoom lens, 11 elements, 28.978 to 135.263 mm, f/4.54 to 7.14

- lens: US6433938B1/embodiment-1
- source: US6433938B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.978 to 135.263
- f_number: 4.54 to 7.14
- half_field_deg: 38.25 to 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements and
one aspheric surface. The focal length is 28.978 to 135.263 mm at f/4.54 to 7.14, with a half field
of 38.25 to 8.7 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.978 | 4.545 | 38.25 | 0.899 | 23.41 | 11.197 | 39.454506 |
| 2 | 62.352 | 5.936 | 18.45 | 17.786 | 10.383 | 4.68 | 57.922001 |
| 3 | 135.263 | 7.145 | 8.7 | 37.727 | 1.242 | 1.324 | 72.15088 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.096 | 2.7 | 1.80518 / 25.42 | element 1 |
| 2 | 59.508 | 6.65 | 1.48749 / 70.23 | element 2 |
| 3 | -5528.039 | 0.2 | air |  |
| 4 | 53.461 | 5 | 1.65844 / 50.88 | element 3 |
| 5 | 287.987 | d5 | air |  |
| 6 | -2652.243 | 1.75 | 1.7725 / 49.6 | element 4 |
| 7 | 17.393 | 4.811 | air |  |
| 8 | -40.39 | 1.6 | 1.72916 / 54.68 | element 5 |
| 9 | 49.193 | 0.2 | air |  |
| 10 | 32.862 | 2.9 | 1.80809 / 22.76 | element 6 |
| 11 | -251.048 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 38.941 | 2.8 | 1.48749 / 70.23 | element 7 |
| 14 | -93.001 | 0.2 | air |  |
| 15 | 30.801 | 2.8 | 1.48749 / 70.23 | element 8 |
| 16 | -244.386 | 2.15 | air |  |
| 17 | -46.901 | 1.54 | 1.84666 / 23.78 | element 9 |
| 18 | -8081.791 | d18 | air |  |
| 19 | 22.664 | 5 | 1.51633 / 64.14 | element 10 |
| 20 | -50.473 | 4.658 | air |  |
| 21 | 89.793 | 1.7 | 1.75512 / 45.6 | element 11, asphere |
| 22 | 24.412 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -3.7818E-05 | -1.1667E-07 | 4.0236E-10 | -1.6813E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.978 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.453 | mm | 0.158 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 62.352 | mm | 0.249 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.917 | mm | 0.232 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 135.263 | mm | 0.541 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.144 | mm | 0.289 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
