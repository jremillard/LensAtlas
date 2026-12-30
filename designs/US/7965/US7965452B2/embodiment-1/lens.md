# Zoom lens, 15 elements, 1 to 19.082 mm, f/1.65 to 3.6

- lens: US7965452B2/embodiment-1
- source: US7965452B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.082
- f_number: 1.65 to 3.6
- half_field_deg: 38.26 to 2.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "High magnification compact zoom lens". It has 15
elements and 4 aspheric surfaces. The focal length is 1 to 19.082 mm at f/1.65 to 3.6, with a half
field of 38.26 to 2.24 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d20 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 38.256 | 0.1659 | 12.3677 | 3.3875 | 0.4229 | 0.003524 |
| 2 | 4.343 | 2.6 | 9.618 | 8.0156 | 4.5178 | 2.1578 | 1.6528 | 0.005598 |
| 3 | 19.082 | 3.6 | 2.238 | 12.0596 | 0.4739 | 2.1485 | 1.662 | -0.005453 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.6556 | 0.4028 | 1.90366 / 31.31 | element 1 |
| 2 | 13.4778 | 2.831 | 1.497 / 81.61 | element 2 |
| 3 | -45.0882 | 0.0355 | air |  |
| 4 | 14.5207 | 1.5745 | 1.72916 / 54.67 | element 3 |
| 5 | 73.3948 | 0.0355 | air |  |
| 6 | 16.5815 | 1.0146 | 1.83481 / 42.72 | element 4 |
| 7 | 41.1397 | d7 | air |  |
| 8 | 13.3663 | 0.0474 | 1.5361 / 41.2 | element 5, asphere |
| 9 | 10.7661 | 0.1896 | 1.883 / 40.8 | element 6 |
| 10 | 2.2512 | 1.7006 | air |  |
| 11 | -3.6114 | 0.1422 | 1.62004 / 36.3 | element 7 |
| 12 | 5.0993 | 0.7808 | 1.94595 / 17.98 | element 8 |
| 13 | -21.4719 | d13 | air |  |
| 14 | infinity | 1.1848 | air | stop |
| 15 | 4.4935 | 0.8294 | 1.68893 / 31.16 | element 9, asphere |
| 16 | -29.5955 | 0.4739 | 1.834 / 37.34 | element 10 |
| 17 | 4.7393 | 0.3324 | air |  |
| 18 | 5.802 | 0.1185 | 1.8061 / 33.27 | element 11 |
| 19 | 3.6662 | 0.7453 | 1.48749 / 70.44 | element 12 |
| 20 | -28.9053 | d20 | air |  |
| 21 | 3.3229 | 1.4828 | 1.6935 / 53.34 | element 13, asphere |
| 22 | -6.761 | 0.0355 | air | asphere |
| 23 | -13.9305 | 0.1185 | 1.834 / 37.34 | element 14 |
| 24 | 2.4849 | 1.3766 | 1.497 / 81.61 | element 15 |
| 25 | -7.4707 | d25 | air |  |
| 26 | infinity | 0.1019 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.4645 | 1.618 / 63.39 |  |
| 28 | infinity | 0.2915 | air |  |
| 29 | infinity | 0.4028 | 1.5168 / 64.2 |  |
| 30 | infinity | 3.673 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.89736E-03 | -2.07478E-04 | 9.90963E-06 | -7.81114E-07 |
| 15 | 0 | -9.63562E-05 | -3.76299E-06 | -8.86104E-06 | 1.16385E-06 |
| 21 | 0 | -7.77717E-04 | -3.0506E-04 | 7.58612E-05 | 4.05168E-06 |
| 22 | 0 | 5.43664E-03 | -9.31646E-04 | 3.40591E-04 | -3.17582E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 4.343 | mm | 0.0174 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 19.082 | mm | 0.0763 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
