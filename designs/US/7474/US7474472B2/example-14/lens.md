# Zoom lens, 7 elements, 8.14 to 23.45 mm, f/1.86 to 3.68

- lens: US7474472B2/example-14
- source: US7474472B2
- example: Example 14, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.14 to 23.45
- f_number: 1.86 to 3.68
- half_field_deg: 30.43 to 10.695
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging system comprising the
same". It has 7 elements and 9 aspheric surfaces. The focal length is 8.14 to 23.45 mm at f/1.86 to
3.68, with a half field of 30.43 to 10.695 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 8.14 | 1.86 | 30.43 | 20.49 | 4.12 | 1.11 | 3.67 |
| 2 | 14 | 2.31 | 17.645 | 6.87 | 3.63 | 7.4 | 1.8 |
| 3 | 23.45 | 3.68 | 10.695 | 5.23 | 17.92 | 5.08 | 0.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.621 | 0.9 | 1.43875 / 94.93 | element 1, asphere |
| 2 | 13.27 | d2 | air | asphere |
| 3 | 18.91 | 1.83 | 1.76802 / 49.24 | element 2, asphere |
| 4 | -52.548 | 0.1 | air | asphere |
| 5 | 7.084 | 2.9 | 1.883 / 40.76 | element 3 |
| 6 | 27.98 | 0.55 | 1.83918 / 23.85 | element 4 |
| 7 | 5.338 | 1.72 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -7.79 | 0.8 | 1.92286 / 18.9 | element 5 |
| 10 | -11.396 | 0.15 | air |  |
| 11 | 60.657 | 2.34 | 1.76802 / 49.24 | element 6, asphere |
| 12 | -11.972 | d12 | air | asphere |
| 13 | -26.874 | 1 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -17.612 | d14 | air | asphere |
| 15 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.134 | 2.47196E-07 | 2.34297E-07 | 0 | 2.18338E-10 |
| 2 | -1.454 | 1.35646E-05 | -1.44746E-07 | 6.88829E-09 | 2.18338E-10 |
| 3 | -0.093 | 3.65504E-05 | -1.10311E-07 | -4.25458E-08 | 2.18338E-10 |
| 4 | -18.402 | 3.23935E-05 | -6.55955E-07 | -3.93067E-08 | 4.20213E-10 |
| 7 | 0.004 | 1.46877E-04 | 8.79444E-06 | 1.86813E-07 | 8.06203E-09 |
| 11 | -12.098 | -1.3766E-04 | 1.15212E-06 | -2.15963E-07 | -2.42168E-09 |
| 12 | -0.296 | -5.40491E-05 | -2.16122E-06 | -3.79109E-08 | -2.42168E-09 |
| 13 | -5.302 | -3.55522E-04 | 2.30162E-05 | 1.38995E-08 | 0 |
| 14 | 0 | 0 | 2.63358E-05 | 1.38995E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.14 | mm | 0.0326 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 23.45 | mm | 0.0938 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
