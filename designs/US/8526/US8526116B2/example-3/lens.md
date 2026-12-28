# Zoom lens, 11 elements, 5.01 to 48.18 mm, f/3.99 to 6.81

- lens: US8526116B2/example-3
- source: US8526116B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.01 to 48.18
- f_number: 3.99 to 6.81
- half_field_deg: 39.81 to 4.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 11 elements and 9 aspheric surfaces. The focal length is
5.01 to 48.18 mm at f/3.99 to 6.81, with a half field of 39.81 to 4.73 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.01 | 3.99 | 39.815 | 0.5 | 13.22 | 5.33 | 9.29 | 1.15 |
| 2 | 14.01 | 6.06 | 15.625 | 6.34 | 7.37 | 1.4 | 11.2 | 3.17 |
| 3 | 48.18 | 6.81 | 4.73 | 12.94 | 0.78 | 0.93 | 3.66 | 11.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.182 | 0.6 | 1.91082 / 35.25 | element 1 |
| 2 | 26.698 | 1.3 | air |  |
| 3 | infinity | 12.5 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 27.415 | 2.51 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -20.194 | 0.2 | air | asphere |
| 7 | 14.115 | 2.3 | 1.497 / 81.61 | element 3 |
| 8 | -75.293 | d8 | air |  |
| 9 | 19.065 | 0.4 | 1.85135 / 40.1 | element 4, asphere |
| 10 | 4.007 | 3.03 | air | asphere |
| 11 | -5.658 | 0.4 | 1.7725 / 49.6 | element 5 |
| 12 | -10.96 | 0.2 | air |  |
| 13 | 34.741 | 1.29 | 1.92286 / 20.88 | element 6 |
| 14 | -21.223 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.618 | 2.25 | 1.58313 / 59.38 | element 7, asphere |
| 17 | -400.19 | 2.85 | air | asphere |
| 18 | 35.885 | 0.4 | 1.91082 / 35.25 | element 8 |
| 19 | 4.908 | 2.5 | 1.4971 / 81.56 | element 9 |
| 20 | -9.691 | d20 | air | asphere |
| 21 | -10.122 | 0.4 | 1.883 / 40.76 | element 10 |
| 22 | 58.737 | d22 | air |  |
| 23 | 18.828 | 2.25 | 1.53071 / 55.69 | element 11, asphere |
| 24 | -10.493 | 0.6 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -7.68593E-05 | -2.08825E-07 | -2.60631E-09 | 0 |
| 6 | 0 | -7.72156E-06 | -2.45929E-07 | -3.49853E-09 | 0 |
| 9 | 0 | -3.40844E-04 | 8.15533E-06 | 1.31968E-09 | 0 |
| 10 | 0 | -1.37937E-03 | -5.08949E-05 | 2.12493E-07 | -2.74517E-07 |
| 16 | 0 | -2.70089E-04 | -6.54167E-06 | -4.3411E-08 | 0 |
| 17 | 0 | 1.45744E-04 | -8.09878E-06 | 1.63509E-07 | 0 |
| 20 | 0 | 1.43426E-04 | 3.0158E-06 | -3.98364E-07 | 0 |
| 23 | 0 | -4.60178E-04 | 2.72937E-05 | -1.21822E-06 | -5.38348E-10 |
| 24 | 0 | 2.73798E-04 | -6.72354E-09 | -5.96964E-07 | -2.03935E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.01 | mm | 0.02 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 14.01 | mm | 0.056 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 48.18 | mm | 0.193 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
