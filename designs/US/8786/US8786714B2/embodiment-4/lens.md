# Zoom lens, 11 elements, 5.36 to 17.1 mm, f/1.441 to 2.45

- lens: US8786714B2/embodiment-4
- source: US8786714B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.36 to 17.1
- f_number: 1.441 to 2.45
- half_field_deg: 39.555 to 15.142
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and imaging apparatus
including the same". It has 11 elements and 8 aspheric surfaces. The focal length is 5.36 to 17.1 mm
at f/1.441 to 2.45, with a half field of 39.555 to 15.142 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.36 | 1.441 | 39.555 | 1.11 | 14.76 | 4.6 | 2 | 0.6 |
| 2 | 10.51 | 2.17 | 23.71 | 5.2 | 5.74 | 10.66 | 1.56 | 0.62 |
| 3 | 17.1 | 2.45 | 15.1415 | 10.5 | 0.8 | 13.2 | 3.49 | 0.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.996 | 0.8 | 1.946 / 17.98 | element 1 |
| 2 | 17.515 | 3.88 | 1.883 / 40.81 | element 2 |
| 3 | 71.697 | d3 | air |  |
| 4 | 100 | 1 | 1.85 / 40.5 | element 3, asphere |
| 5 | 5.516 | 4.54 | air | asphere |
| 6 | -21 | 0.6 | 1.437 / 95.1 | element 4 |
| 7 | 32.589 | 0.1 | air |  |
| 8 | 17.519 | 1.79 | 2.003 / 19.32 | element 5 |
| 9 | 97.872 | d9 | air |  |
| 10 | 12.273 | 2.29 | 1.85 / 40.5 | element 6, asphere |
| 11 | -106.442 | 0.1 | air | asphere |
| 12 | 6.774 | 2.65 | 1.437 / 95.1 | element 7 |
| 13 | 38.754 | 0.45 | 1.847 / 23.78 | element 8 |
| 14 | 6.86 | 1.76 | air |  |
| 15 | infinity | 2.34 | air | stop |
| 16 | -11.822 | 0.5 | 1.847 / 23.78 | element 9 |
| 17 | -90 | 0.1 | air |  |
| 18 | 12.47 | 2 | 1.69 / 52.8 | element 10, asphere |
| 19 | -13.986 | d19 | air | asphere |
| 20 | 10.781 | 2.5 | 1.543 / 56 | element 11, asphere |
| 21 | 123.916 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.517 / 64.2 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.517 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1 | -1.274482E-04 | 1.487297E-06 | -6.581816E-09 | 0 |
| 5 | -0.851054 | 4.882444E-05 | -1.53328E-06 | 6.000471E-08 | 0 |
| 10 | 1.150879 | -1.090996E-04 | 2.897069E-08 | 0 | 0 |
| 11 | 9.841687 | 2.591487E-05 | 1.026153E-06 | 7.571405E-09 | 0 |
| 18 | -0.973838 | -1.193225E-04 | 0 | 0 | 0 |
| 19 | -0.965998 | 2.962936E-04 | 0 | 0 | 0 |
| 20 | -3.668189 | 5.619275E-04 | 1.053851E-06 | -1.046949E-07 | 6.007737E-09 |
| 21 | 50 | 5.266573E-04 | -7.631143E-06 | 1.701526E-07 | 3.556697E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.36 | mm | 0.0214 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 10.51 | mm | 0.042 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 17.1 | mm | 0.0684 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.03 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.62 | mm | 0.042 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.63 | mm | 0.03 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
