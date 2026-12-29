# Zoom lens, 7 elements, 6.011 to 17.991 mm, f/2.58 to 4.77

- lens: US6771432B2/example-1
- source: US6771432B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.011 to 17.991
- f_number: 2.58 to 4.77
- half_field_deg: 32.7 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.011 to 17.991 mm at
f/2.58 to 4.77, with a half field of 32.7 to 11.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.01125 | 2.582 | 32.7 | 0.78801 | 9.39271 | 11.1332 | 2.19671 | 4.12457 |
| 2 | 10.40282 | 3.5145 | 19.6 | 4.80346 | 5.38074 | 5.78312 | 8.56256 | 3.11055 |
| 3 | 17.99133 | 4.7679 | 11.4 | 8.70695 | 1.47422 | 1.48451 | 14.78227 | 1.18821 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.01 | 1 | 1.801 / 34.97 | element 1 |
| 2 | 9.9641 | 2.9 | air |  |
| 3 | infinity | 12 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 23.695 | 3.54 | 1.741 / 52.64 | element 2 |
| 6 | -23.6475 | d6 | air |  |
| 7 | -377.9014 | 0.8 | 1.8061 / 40.92 | element 3, asphere |
| 8 | 6.4536 | 0.7 | air | asphere |
| 9 | 6.8913 | 2.2 | 1.7552 / 27.51 | element 4 |
| 10 | 16.1043 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.5543 | 6.1695 | 1.7432 / 49.34 | element 5, asphere |
| 13 | -13 | 1 | 1.84666 / 23.78 | element 6 |
| 14 | 13.1848 | d14 | air | asphere |
| 15 | 12.303 | 1.8 | 1.7432 / 49.34 | element 7, asphere |
| 16 | 1061.3553 | d16 | air |  |
| 17 | infinity | 1.9 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.3565 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 5.2999E-04 | -2.1607E-05 | 1.83E-07 |
| 8 | 0 | 5.805E-04 | -1.0603E-05 | -7.5526E-07 |
| 12 | 0 | 5.1734E-05 | 1.0455E-06 | -3.4185E-08 |
| 14 | 0 | 8.4429E-04 | 2.1473E-05 | 7.3738E-07 |
| 15 | 0 | -6.2738E-05 | 7.6642E-06 | -2.0106E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.01125 | mm | 0.024 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.40282 | mm | 0.0416 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.99133 | mm | 0.072 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
