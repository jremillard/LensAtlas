# Zoom lens, 7 elements, 8.17 to 23.49 mm, f/1.86 to 3.35

- lens: US7474472B2/example-8
- source: US7474472B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.17 to 23.49
- f_number: 1.86 to 3.35
- half_field_deg: 30.655 to 10.395
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging system comprising the
same". It has 7 elements and 6 aspheric surfaces. The focal length is 8.17 to 23.49 mm at f/1.86 to
3.35, with a half field of 30.655 to 10.395 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 8.17 | 1.86 | 30.655 | 18.23 | 5.72 | 1.47 | 1.2 |
| 2 | 12.51 | 2.25 | 19.35 | 9.18 | 9.27 | 2.41 | 0.54 |
| 3 | 23.49 | 3.35 | 10.395 | 2.05 | 19.64 | 2.19 | 0.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.204 | 0.9 | 1.497 / 81.54 | element 1, asphere |
| 2 | 17.545 | 1.8 | 1.84666 / 23.78 | element 2 |
| 3 | 23.794 | d3 | air | asphere |
| 4 | infinity | 0.1 | air | stop |
| 5 | 18.034 | 2.2 | 1.6935 / 53.21 | element 3, asphere |
| 6 | -27.012 | 0.1 | air | asphere |
| 7 | 6.333 | 2.6 | 1.883 / 40.76 | element 4 |
| 8 | 12.298 | 0.6 | 1.92286 / 20.88 | element 5 |
| 9 | 4.561 | d9 | air |  |
| 10 | 53.796 | 2.8 | 1.7432 / 49.34 | element 6 |
| 11 | -14 | d11 | air | asphere |
| 12 | -24.948 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 13 | -14.904 | d13 | air |  |
| 14 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.98101E-05 | 2.62991E-07 | -1.54568E-08 | 5.46523E-10 | -8.17649E-12 | 3.64148E-14 |
| 3 | 0 | -1.34508E-05 | 8.32834E-08 | 2.05078E-08 | -3.59245E-10 | 0 | 0 |
| 5 | -2.484 | -4.56019E-05 | 1.56225E-07 | -5.92118E-08 | -5.94787E-11 | 0 | 0 |
| 6 | -1.006 | -7.09011E-07 | -5.19547E-07 | -3.21483E-08 | -3.47781E-10 | 0 | 0 |
| 11 | -3.068 | -1.15031E-04 | -1.41621E-06 | 2.96767E-08 | 0 | 0 | 0 |
| 12 | 0 | -1.17795E-03 | 1.48055E-05 | -1.8196E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.17 | mm | 0.0327 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 12.51 | mm | 0.05 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 23.49 | mm | 0.094 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
