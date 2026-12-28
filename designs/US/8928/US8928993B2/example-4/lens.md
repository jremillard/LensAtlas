# Zoom lens, 8 elements, 5.03 to 24.14 mm, f/1.93 to 3.02

- lens: US8928993B2/example-4
- source: US8928993B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.03 to 24.14
- f_number: 1.93 to 3.02
- half_field_deg: 38.3 to 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 3 aspheric surfaces. The focal length is 5.03 to 24.14 mm at f/1.93 to
3.02, with a half field of 38.3 to 9.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.03 | 1.93 | 38.3 | 0.3 | 18.53 | 6.16 | 2.8 |
| 2 | 11 | 2.39 | 19.985 | 5.92 | 6.56 | 6.99 | 6.12 |
| 3 | 24.14 | 3.02 | 9.195 | 14.81 | 1.45 | 12.26 | 7.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.317 | 2.07 | 1.497 / 81.61 | element 1 |
| 2 | 136.73 | d2 | air |  |
| 3 | 51.381 | 0.7 | 1.91082 / 35.25 | element 2 |
| 4 | 6.845 | 3.28 | air |  |
| 5 | -19.045 | 0.6 | 1.816 / 46.62 | element 3 |
| 6 | 52.685 | 0.2 | air |  |
| 7 | 18.317 | 1.39 | 1.92286 / 18.9 | element 4 |
| 8 | -132.373 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 7.433 | 1.99 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -26.249 | 0.1 | air | asphere |
| 12 | 8.035 | 2.16 | 1.91082 / 35.25 | element 6 |
| 13 | -75.166 | 0.45 | 1.8081 / 22.76 | element 7 |
| 14 | 4.371 | d14 | air |  |
| 15 | 9.5 | 1.8 | 1.52542 / 55.78 | element 8, asphere |
| 16 | 50.374 | d16 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.2847E-04 | -1.80647E-06 | -5.88729E-08 |
| 11 | 0 | 1.0619E-04 | 1.88197E-08 | 0 |
| 15 | 0 | -1.19691E-04 | 1.16742E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.03 | mm | 0.0201 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 24.14 | mm | 0.0966 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
