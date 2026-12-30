# Zoom lens, 16 elements, 1.000 to 19.042 mm, f/1.65 to 3.60

- lens: US7965452B2/embodiment-3
- source: US7965452B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.000 to 19.042
- f_number: 1.65 to 3.60
- half_field_deg: 38.38 to 2.2435
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "High magnification compact zoom lens". It has 16
elements and 4 aspheric surfaces. The focal length is 1.000 to 19.042 mm at f/1.65 to 3.60, with a
half field of 38.38 to 2.2435 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d22 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.000 | 1.65 | 38.38 | 0.2133 | 12.8918 | 3.6402 | 0.4803 | 0.00624425 |
| 2 | 4.500 | 2.60 | 9.26 | 8.5862 | 4.5189 | 2.2958 | 1.8247 | 0.00980027 |
| 3 | 19.042 | 3.60 | 2.2435 | 12.6312 | 0.4739 | 2.0626 | 2.0578 | 0.00832063 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.2038 | 0.4028 | 1.90366 / 31.31 | element 1 |
| 2 | 14.5735 | 2.596 | 1.497 / 81.61 | element 2 |
| 3 | -44.7867 | 0.0355 | air |  |
| 4 | 14.7986 | 1.5404 | 1.72916 / 54.67 | element 3 |
| 5 | 95.9716 | 0.0355 | air |  |
| 6 | 16.327 | 0.8559 | 1.83481 / 42.72 | element 4 |
| 7 | 31.2796 | d7 | air |  |
| 8 | 17.6748 | 0.0474 | 1.5361 / 41.2 | element 5, asphere |
| 9 | 11.7523 | 0.1896 | 1.883 / 40.8 | element 6 |
| 10 | 2.1934 | 1.5313 | air |  |
| 11 | -3.3743 | 0.1422 | 1.883 / 40.8 | element 7 |
| 12 | -14.218 | 0.0355 | air |  |
| 13 | 26.5108 | 0.1422 | 1.90366 / 31.31 | element 8 |
| 14 | 9.6641 | 0.6703 | 1.94595 / 17.98 | element 9 |
| 15 | -9.6641 | d15 | air |  |
| 16 | infinity | 1.1848 | air | stop |
| 17 | 3.4609 | 0.7833 | 1.68893 / 31.16 | element 10, asphere |
| 18 | 44.0876 | 0.1422 | 1.8061 / 33.27 | element 11 |
| 19 | 3.618 | 0.5368 | air |  |
| 20 | 8.036 | 0.1422 | 1.8061 / 33.27 | element 12 |
| 21 | 4.9364 | 0.7131 | 1.48749 / 70.44 | element 13 |
| 22 | -15.9885 | d22 | air |  |
| 23 | 3.385 | 1.5006 | 1.6935 / 53.34 | element 14, asphere |
| 24 | -8.8783 | 0.0355 | air | asphere |
| 25 | -20.026 | 0.1422 | 1.834 / 37.34 | element 15 |
| 26 | 2.4171 | 1.1653 | 1.497 / 81.61 | element 16 |
| 27 | -7.742 | d27 | air |  |
| 28 | infinity | 0.1019 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.4645 | 1.618 / 63.39 |  |
| 30 | infinity | 0.2915 | air |  |
| 31 | infinity | 0.4028 | 1.5168 / 64.2 |  |
| 32 | infinity | 3.673 | 1.5168 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 4.55156E-03 | -3.51639E-04 | 2.072E-05 | -1.41884E-06 |
| 17 | 0 | -5.99626E-04 | -3.15997E-05 | -5.1213E-06 | -3.0062E-07 |
| 23 | 0 | -4.6794E-04 | -3.02658E-04 | 6.54116E-05 | -2.04795E-06 |
| 24 | 0 | 4.11688E-03 | -6.1984E-04 | 1.62231E-04 | -1.20261E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.000 | mm | 0.004 | printed | table 3 in text.md |
| f_2 | focal length | position 2 | 4.500 | mm | 0.018 | printed | table 3 in text.md |
| f_3 | focal length | position 3 | 19.042 | mm | 0.0762 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
