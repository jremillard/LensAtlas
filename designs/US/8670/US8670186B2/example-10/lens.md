# Zoom lens, 13 elements, 4.73 to 115.89 mm, f/1.65 to 3.29

- lens: US8670186B2/example-10
- source: US8670186B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.73 to 115.89
- f_number: 1.65 to 3.29
- half_field_deg: 33.1 to 1.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 6 aspheric surfaces. The focal length is 4.73 to 115.89 mm at f/1.65 to 3.29, with a
half field of 33.1 to 1.55 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 4.73 | 1.65 | 33.1 | 0.9 | 27.19 | 5.93 | 9.79 |
| 2 | 115.89 | 3.29 | 1.55 | 26.58 | 1.5 | 13.78 | 1.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.2815 | 1.55 | 1.92286 / 20.9 | element 1 |
| 2 | 34.1434 | 6.31 | 1.497 / 81.5 | element 2 |
| 3 | 143.5371 | 0.1 | air |  |
| 4 | 41.3017 | 4.5 | 1.618 / 63.3 | element 3 |
| 5 | 157.2619 | 0.1 | air |  |
| 6 | 32.479 | 3 | 1.72916 / 54.7 | element 4 |
| 7 | 66.0618 | d7 | air |  |
| 8 | 76.5809 | 0.72 | 2.00069 / 25.5 | element 5 |
| 9 | 7.0661 | 3.8 | air |  |
| 10 | -31.0614 | 0.71 | 1.883 / 40.8 | element 6 |
| 11 | 10 | 4.1 | 1.92286 / 20.9 | element 7 |
| 12 | -27.605 | 0.1 | air |  |
| 13 | 34.6344 | 1 | 1.50957 / 56.4 | element 8, asphere |
| 14 | 18.105 | d14 | air | asphere |
| 15 | infinity | 2.09 | air | stop |
| 16 | 12.8011 | 2.8 | 1.80348 / 40.5 | element 9, asphere |
| 17 | -477.5097 | 2.9 | air | asphere |
| 18 | 800 | 0.66 | 1.80518 / 25.4 | element 10 |
| 19 | 12.2673 | d19 | air |  |
| 20 | 18.544 | 3.8 | 1.497 / 81.5 | element 11 |
| 21 | -24.8153 | 1 | air |  |
| 22 | -12.5 | 0.75 | 1.92286 / 18.9 | element 12 |
| 23 | -39.7795 | 0.1 | air |  |
| 24 | 26.5943 | 3.8 | 1.80348 / 40.5 | element 13, asphere |
| 25 | -14.9415 | d25 | air | asphere |
| 26 | infinity | 1.65 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.4 | air |  |
| 28 | infinity | 0.33 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.0221322 | -1.9235797E-03 | 1.3027966E-04 | 1.736652E-05 | 1.5046889E-06 | -3.3345113E-07 | -1.6110754E-07 | -1.3984814E-08 |
| 14 | 0.0918486 | -2.348276E-03 | 1.1799512E-04 | 7.7277771E-06 | -1.9295649E-06 | -4.4497886E-07 | -8.2921405E-08 | -1.8117618E-08 |
| 16 | 0.11414 | -2.0387453E-04 | 2.9989879E-05 | 3.0568721E-06 | 8.3758704E-07 | -8.816837E-08 | -4.1671084E-08 | 2.5841847E-09 |
| 17 | 0.0198806 | 1.2250179E-04 | -1.9184111E-05 | 1.2085674E-05 | 2.2162502E-06 | 9.4573739E-08 | -7.0105553E-08 | -1.5557198E-08 |
| 24 | 3.5688868 | 2.8657767E-04 | -1.7134058E-04 | 1.6753686E-06 | -4.3416944E-07 | 4.6375967E-07 | -1.7513336E-10 | -1.3944979E-08 |
| 25 | 0.720581 | -1.2964779E-04 | 2.1434286E-04 | -4.1522668E-05 | 2.3115174E-06 | 6.2401239E-07 | -3.2871543E-09 | -1.754256E-08 |

| surface | A10 |
|---|---|
| 13 | 6.3300277E-09 |
| 14 | 6.2396871E-09 |
| 16 | 1.9748703E-09 |
| 17 | 5.159748E-09 |
| 24 | 1.2200677E-09 |
| 25 | 1.4799733E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.73 | mm | 0.0189 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 115.89 | mm | 0.464 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
