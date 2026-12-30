# Zoom lens, 18 elements, 24.72 to 131 mm, f/4.12

- lens: US11022783B2/example-1
- source: US11022783B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 131
- f_number: 4.12
- half_field_deg: 41.19 to 9.38
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
18 elements and 5 aspheric surfaces. The focal length is 24.72 to 131 mm at f/4.12, with a half
field of 41.19 to 9.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d25 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 41.19 | 0.7 | 18.75 | 8.43 | 1.8 | 15.03 | 13.502329 |
| 2 | 58.45 | 4.12 | 20.31 | 28.53 | 8.29 | 4.49 | 1.79 | 21.11 | 25.493892 |
| 3 | 131 | 4.12 | 9.38 | 53.13 | 2.5 | 1 | 1.5 | 31.32 | 31.760926 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 234 | 2.1 | 1.8081 / 22.8 | element 1 |
| 2 | 102.222 | 5.39 | 1.6516 / 58.5 | element 2 |
| 3 | 1002.275 | 0.15 | air | |
| 4 | 70.728 | 5.94 | 1.6516 / 58.5 | element 3 |
| 5 | 263.788 | d5 | air | |
| 6 | 53.891 | 1.5 | 1.91082 / 35.3 | element 4, asphere |
| 7 | 17.511 | 7.24 | air | asphere |
| 8 | -89.151 | 1.2 | 1.83481 / 42.7 | element 5 |
| 9 | 18.308 | 6.18 | 1.92119 / 24 | element 6 |
| 10 | -113.117 | 1.99 | air | |
| 11 | -25.28 | 1.2 | 1.62041 / 60.3 | element 7 |
| 12 | -198.845 | d12 | air | |
| 13 | infinity | 0.39 | air | stop |
| 14 | 27.08 | 5.79 | 1.53775 / 74.7 | element 8 |
| 15 | -119.898 | 0.15 | air | |
| 16 | 37.308 | 3.51 | 1.76802 / 49.2 | element 9 |
| 17 | 733.132 | 3.46 | air | asphere |
| 18 | -44.437 | 1.2 | 1.91082 / 35.3 | element 10 |
| 19 | 18.367 | 7.05 | 1.64766 / 38.1 | element 11 |
| 20 | -536.395 | d20 | air | |
| 21 | 28.116 | 5.56 | 1.59522 / 67.7 | element 12 |
| 22 | -137.421 | 0.15 | air | |
| 23 | 31.02 | 1.1 | 2.001 / 29.1 | element 13 |
| 24 | 17.46 | 7.68 | 1.58313 / 59.4 | element 14 |
| 25 | -100.096 | d25 | air | asphere |
| 26 | -527.022 | 2.91 | 2.001 / 29.1 | element 15 |
| 27 | -42.249 | 1.5 | 1.854 / 40.4 | element 16 |
| 28 | 60.01 | d28 | air | asphere |
| 29 | -18.813 | 1.4 | 1.7725 / 49.6 | element 17 |
| 30 | -47.244 | 0.15 | air | |
| 31 | 124.255 | 4.4 | 1.76182 / 26.5 | element 18 |
| 32 | -93.259 | d32 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.42814E-06 | 4.56859E-08 | -1.41731E-10 | 1.88542E-13 |
| 7 | 0 | -5.94471E-06 | 4.51548E-08 | 0 | 0 |
| 17 | 0 | 2.00066E-06 | -1.04974E-08 | 1.91606E-12 | -6.47401E-14 |
| 25 | 0 | 1.87555E-05 | 1.45857E-08 | -8.18426E-11 | 5.26187E-13 |
| 28 | 0 | -1.34460E-06 | -8.69731E-09 | 6.53417E-11 | -2.51887E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.5 | mm | 0.054 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 58.45 | mm | 0.234 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.49 | mm | 0.102 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.74 | mm | 0.127 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text heads the last asphere "Thirty-eighth surface". The asterisk in the lens table is at
  surface 28, and only there real rays focus.
