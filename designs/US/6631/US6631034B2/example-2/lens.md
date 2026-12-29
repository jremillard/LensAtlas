# Zoom lens, 14 elements, 14.376 to 139.388 mm, f/3.57 to 4.26

- lens: US6631034B2/example-2
- source: US6631034B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.376 to 139.388
- f_number: 3.57 to 4.26
- half_field_deg: 38.4 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 14 elements and
5 aspheric surfaces. The focal length is 14.376 to 139.388 mm at f/3.57 to 4.26, with a half field
of 38.4 to 4.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.376 | 3.566 | 38.4 | 0.97 | 10.453 | 1.273 | 19.3 | 38.184929 |
| 2 | 40.209 | 4.181 | 14.85 | 15.778 | 7.129 | 21.838 | 3.606 | 46.635749 |
| 3 | 139.388 | 4.261 | 4.3 | 39.992 | 1.21 | 23.309 | 0.958 | 41.431668 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.612 | 1.6 | 1.80518 / 25.42 | element 1 |
| 2 | 47.537 | 8.9 | 1.497 / 81.54 | element 2 |
| 3 | -911.563 | 0.11 | air |  |
| 4 | 46.118 | 5.35 | 1.603 / 65.44 | element 3 |
| 5 | 159.851 | d5 | air |  |
| 6 | 28.606 | 0.9 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 10.687 | 5.378 | air |  |
| 8 | -33.696 | 0.7 | 1.7725 / 49.6 | element 5, asphere |
| 9 | 27.451 | 0.1 | air |  |
| 10 | 17.603 | 5.01 | 1.84666 / 23.78 | element 6 |
| 11 | -194.977 | 1.277 | air |  |
| 12 | -28.639 | 1.433 | 1.6968 / 55.53 | element 7 |
| 13 | 47.839 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 22.954 | 3.3 | 1.497 / 81.54 | element 8, asphere |
| 16 | -12.112 | 0.55 | 1.74077 / 27.79 | element 9 |
| 17 | -16.744 | d17 | air |  |
| 18 | -29.364 | 1.95 | 1.84666 / 23.78 | element 10 |
| 19 | -17.758 | 0.7 | 1.741 / 52.64 | element 11 |
| 20 | 94.97 | d20 | air |  |
| 21 | 59.891 | 7 | 1.6968 / 55.53 | element 12 |
| 22 | -30.051 | 0.7 | 1.76182 / 26.52 | element 13 |
| 23 | 1176.038 | 0.1 | air |  |
| 24 | 38.852 | 7.35 | 1.497 / 81.54 | element 14, asphere |
| 25 | -27.714 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.2062E-05 | -4.9756E-08 | 4.353E-10 | 0 |
| 8 | 0 | 2.3875E-05 | -7.6468E-08 | -1.0527E-09 | -1.1541E-11 |
| 15 | 0 | -5.1244E-05 | 6.2498E-08 | 7.3532E-10 | -1.1174E-11 |
| 24 | 0 | -1.3406E-05 | 1.1307E-08 | -3.6329E-11 | 1.0256E-13 |
| 25 | 0 | 9.6391E-06 | 7.7181E-09 | -4.4855E-11 | 1.5297E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.376 | mm | 0.0575 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.186 | mm | 0.153 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 40.209 | mm | 0.161 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.639 | mm | 0.187 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 139.388 | mm | 0.558 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.437 | mm | 0.166 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
