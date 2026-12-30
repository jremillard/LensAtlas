# Zoom lens, 21 elements, 152.76 to 391.36 mm, f/4.58

- lens: US10955644B2/example-51
- source: US10955644B2
- example: Example 51, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 152.76 to 391.36
- f_number: 4.58
- half_field_deg: 4.03 to 1.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 21 elements and 2 aspheric surfaces. The
focal length is 152.76 to 391.36 mm at f/4.58, with a half field of 4.03 to 1.57 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d20 |
|---|---|---|---|---|---|---|
| 1 | 152.76 | 4.58 | 4.03 | 47.19 | 27.27 | 37.82 |
| 2 | 244.55 | 4.58 | 2.515 | 71.14 | 17.39 | 23.74 |
| 3 | 391.36 | 4.58 | 1.57 | 84.39 | 2 | 25.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 212.744 | 2.5 | 1.8061 / 33.27 | element 1 |
| 2 | 105.176 | 13.3 | 1.43875 / 94.66 | element 2 |
| 3 | -430.512 | 0.3 | air |  |
| 4 | 98.328 | 11 | 1.497 / 81.54 | element 3 |
| 5 | 1296.115 | d5 | air |  |
| 6 | 1294.917 | 5.2 | 1.90366 / 31.32 | element 4 |
| 7 | -61.847 | 1.5 | 1.6968 / 55.53 | element 5 |
| 8 | -329.996 | 2.84 | air |  |
| 9 | -1144.889 | 1.5 | 1.6968 / 55.53 | element 6 |
| 10 | 32.781 | 4.26 | 1.90366 / 31.32 | element 7 |
| 11 | 79.252 | 4.21 | air |  |
| 12 | 299.599 | 1.5 | 1.83481 / 42.71 | element 8 |
| 13 | 60.291 | 4.2 | air |  |
| 14 | -40.073 | 1.5 | 1.804 / 46.57 | element 9 |
| 15 | 217.512 | d15 | air |  |
| 16 | 69.46 | 5.2 | 1.497 / 81.54 | element 10, asphere |
| 17 | -104.254 | 0.3 | air | asphere |
| 18 | 193.223 | 1.4 | 1.90366 / 31.32 | element 11 |
| 19 | 60.966 | 5.45 | 1.497 / 81.54 | element 12 |
| 20 | -82.319 | d20 | air |  |
| 21 | 33.173 | 6.96 | 1.59282 / 68.63 | element 13 |
| 22 | 188.697 | 2 | air |  |
| 23 | infinity | 15.94 | air | stop |
| 24 | 160.026 | 1.3 | 1.92286 / 20.88 | element 14 |
| 25 | 733.373 | 1 | 1.497 / 81.54 | element 15 |
| 26 | 32.631 | 1.82 | air |  |
| 27 | -132.411 | 1 | 1.6228 / 57.05 | element 16 |
| 28 | 50.178 | 3.5 | air |  |
| 29 | -71.835 | 1.8 | 1.62299 / 58.16 | element 17 |
| 30 | -29.423 | 0.43 | air |  |
| 31 | 36.322 | 2.39 | 1.62299 / 58.16 | element 18 |
| 32 | -101.148 | 0.94 | air |  |
| 33 | -30.113 | 1 | 1.8061 / 33.27 | element 19 |
| 34 | 80.083 | 48.8 | air |  |
| 35 | 85.101 | 7.26 | 1.58144 / 40.75 | element 20 |
| 36 | -29.212 | 1.5 | 1.883 / 40.76 | element 21 |
| 37 | -44.842 | 27.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -4.43829E-07 | 5.54012E-10 | 7.07238E-13 |
| 17 | 0 | 1.10979E-06 | 3.60298E-10 | 1.21521E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 152.76 | mm | 0.611 | printed | lens table of Example 51 in text.md |
| f_2 | focal length | position 2 | 244.55 | mm | 0.978 | printed | lens table of Example 51 in text.md |
| f_3 | focal length | position 3 | 391.36 | mm | 1.57 | printed | lens table of Example 51 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
