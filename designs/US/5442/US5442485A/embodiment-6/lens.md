# Zoom lens, 18 elements, 29.25 to 160.096 mm, f/4.65 to 5.8

- lens: US5442485A/embodiment-6
- source: US5442485A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.25 to 160.096
- f_number: 4.65 to 5.8
- half_field_deg: 36.44 to 7.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 18 elements and
2 aspheric surfaces. The focal length is 29.25 to 160.096 mm at f/4.65 to 5.8, with a half field of
36.44 to 7.68 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d24 | d34 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 29.25 | 4.646 | 36.44 | 1 | 17.314 | 9.106 | 7.475 | 0.252 | 39.338507 |
| 2 | 62.55 | 5.1 | 19.05 | 14.773 | 10.385 | 5.444 | 3.992 | 25.904 | 39.345849 |
| 3 | 160.096 | 5.8 | 7.68 | 36.45 | 3.353 | 1 | 1 | 41.567 | 39.331545 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.706 | 1 | 1.84666 / 23.88 | element 1 |
| 2 | 75.5637 | 0.519 | air |  |
| 3 | 84.8417 | 5.35 | 1.713 / 53.84 | element 2 |
| 4 | -545.5036 | 0.1 | air |  |
| 5 | 54.3103 | 6.1712 | 1.497 / 81.61 | element 3 |
| 6 | 492.3156 | d6 | air |  |
| 7 | 840.2819 | 1 | 1.863 / 41.53 | element 4 |
| 8 | 30.7368 | 3.1078 | air |  |
| 9 | -474.2804 | 1 | 1.83481 / 42.72 | element 5 |
| 10 | 29.7177 | 0.9315 | air |  |
| 11 | 31.6929 | 4.4298 | 1.84666 / 23.88 | element 6 |
| 12 | -60.3922 | 0.1 | air |  |
| 13 | -61.0418 | 1 | 1.795 / 45.29 | element 7 |
| 14 | 60.9722 | d14 | air |  |
| 15 | -32.9668 | 1 | 1.589 / 48.61 | element 8 |
| 16 | 37.8426 | 1.9965 | 1.80518 / 25.43 | element 9 |
| 17 | 452.8147 | 1.0924 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 34.9228 | 2.9363 | 1.67 / 57.33 | element 10 |
| 20 | -237.3379 | 0.1 | air |  |
| 21 | 32.7873 | 4.1566 | 1.497 / 81.61 | element 11 |
| 22 | -55.0571 | 0.8266 | air |  |
| 23 | -32.2255 | 1 | 1.84666 / 23.88 | element 12, asphere |
| 24 | -517.2579 | d24 | air |  |
| 25 | 29.8393 | 4.6573 | 1.54072 / 47.2 | element 13 |
| 26 | -67.6199 | 0.15 | air |  |
| 27 | 30.1278 | 1.0632 | 1.816 / 46.62 | element 14 |
| 28 | 16.383 | 0.096 | air |  |
| 29 | 16.6898 | 3.5068 | 1.497 / 81.61 | element 15 |
| 30 | 41.3767 | 0.55 | air |  |
| 31 | 45.4421 | 2.0664 | 1.74 / 28.29 | element 16 |
| 32 | 83.1446 | 1.1298 | air |  |
| 33 | -5285.6386 | 2.1165 | 1.7432 / 49.31 | element 17, asphere |
| 34 | 33.8261 | d34 | air |  |
| 35 | 40.7211 | 3.0485 | 1.497 / 81.61 | element 18 |
| 36 | 69.6646 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 1.0309E-06 | 1.153E-08 | -1.4336E-11 | 1.6316E-13 |
| 33 | 0 | -3.4215E-05 | -5.5083E-08 | 5.7763E-11 | -1.1671E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.25 | mm | 0.117 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 62.55 | mm | 0.25 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 160.096 | mm | 0.64 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
