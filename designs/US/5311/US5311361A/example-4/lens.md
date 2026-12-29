# Zoom lens, 9 elements, 36.22 to 67.98 mm, f/4.6 to 5.7

- lens: US5311361A/example-4
- source: US5311361A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 67.98
- f_number: 4.6 to 5.7
- half_field_deg: 32.5 to 17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small three-unit zoom lens". It has 9
elements and 2 aspheric surfaces. The focal length is 36.22 to 67.98 mm at f/4.6 to 5.7, with a half
field of 32.5 to 17 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 36.22 | 4.6 | 32.5 | 1.88 | 16.73 | 21.398633 |
| 2 | 49.61 | 5.2 | 23.5 | 7.06 | 8.95 | 24.187387 |
| 3 | 67.98 | 5.7 | 17 | 12.4 | 1.2 | 26.568305 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.641 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 27.491 | 6.34 | 1.56883 / 56.34 | element 2 |
| 3 | 121.681 | 0.15 | air |  |
| 4 | 23.394 | 3.59 | 1.53996 / 59.57 | element 3 |
| 5 | 43.247 | d5 | air |  |
| 6 | 480.607 | 1.2 | 1.72916 / 54.68 | element 4 |
| 7 | 19.456 | 1.68 | air |  |
| 8 | 37.242 | 1.04 | 1.7725 / 49.66 | element 5 |
| 9 | 15.902 | 2.7 | air |  |
| 10 | 18.063 | 2.61 | 1.76182 / 26.52 | element 6 |
| 11 | 35.918 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 10.979 | 7.52 | 1.51633 / 64.15 | element 7, asphere |
| 14 | -14.332 | 0.2 | air |  |
| 15 | -12.439 | 1 | 1.7847 / 26.22 | element 8 |
| 16 | -23.18 | 10.2 | air |  |
| 17 | -7.236 | 1.17 | 1.7725 / 49.66 | element 9, asphere |
| 18 | -11.779 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -2.0475E-05 | -1.7753E-07 | 5.8664E-09 |
| 17 | 0 | -3.8642E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 21.4 | mm | 0.0856 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 49.61 | mm | 0.198 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.18 | mm | 0.0967 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.98 | mm | 0.272 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.56 | mm | 0.106 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
