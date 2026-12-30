# Zoom lens, 12 elements, 5.07 to 24.35 mm, f/3.57 to 5.1

- lens: US7593168B2/example-2
- source: US7593168B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 24.35
- f_number: 3.57 to 5.1
- half_field_deg: 41.03 to 9.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus using the
same". It has 12 elements and 8 aspheric surfaces. The focal length is 5.07 to 24.35 mm at f/3.57 to
5.1, with a half field of 41.03 to 9.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.57 | 41.03 | 0.62 | 8.51 | 5.15 | 1.2 | 1.5 | 5.43 |
| 2 | 11.07 | 3.95 | 18.79 | 5.37 | 3.73 | 2.62 | 3.76 | 2.53 | 4.41 |
| 3 | 24.35 | 5.1 | 9.14 | 8.61 | 0.5 | 2 | 4.35 | 6.41 | 0.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.253 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 9.487 | 2.94 | air | asphere |
| 3 | infinity | 11.19 | 1.90366 / 31.31 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 101.594 | 2.5 | 1.58913 / 61.25 | element 2, asphere |
| 6 | -14.196 | 0.1 | air | asphere |
| 7 | 16.032 | 2.29 | 1.603 / 65.44 | element 3 |
| 8 | -50.375 | d8 | air |  |
| 9 | -22.744 | 0.5 | 1.883 / 40.76 | element 4 |
| 10 | 7.719 | 0.47 | air |  |
| 11 | 14.464 | 2 | 1.92286 / 20.88 | element 5 |
| 12 | -12.45 | 0.5 | 1.864 / 40.6 | element 6 |
| 13 | 10.203 | d13 | air | asphere |
| 14 | 9.712 | 1.7 | 1.77377 / 47.17 | element 7, asphere |
| 15 | -403.924 | 0.9 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 18.458 | 2.42 | 1.7725 / 49.6 | element 8 |
| 18 | -6.536 | 0.5 | 1.84666 / 23.78 | element 9 |
| 19 | -22.819 | d19 | air |  |
| 20 | 14.335 | 2.44 | 1.618 / 63.33 | element 10 |
| 21 | -6.682 | 0.48 | 1.90366 / 31.31 | element 11 |
| 22 | 6.468 | d22 | air |  |
| 23 | 60.124 | 2.57 | 1.58913 / 61.25 | element 12, asphere |
| 24 | -7.735 | d24 | air | asphere |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.61666E-05 | 3.32247E-07 | 1.87992E-08 | 0 |
| 5 | 0 | -8.99513E-05 | 3.06688E-07 | -7.89909E-09 | 5.30177E-11 |
| 6 | 0 | -5.91189E-05 | -1.93342E-07 | -5.07913E-09 | -3.86942E-11 |
| 13 | 0 | -6.32605E-04 | 7.92596E-06 | -9.82033E-07 | 0 |
| 14 | 0 | 5.81654E-04 | 1.58228E-05 | 2.52873E-06 | 9.05572E-09 |
| 15 | 0 | 9.18061E-04 | 1.82871E-05 | 3.83047E-06 | 3.18159E-08 |
| 23 | 0 | 3.89094E-04 | 5.9422E-06 | -4.03564E-07 | -3.04291E-08 |
| 24 | 0 | 4.72846E-04 | 9.87695E-06 | -1.19371E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.07 | mm | 0.0443 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 24.35 | mm | 0.0974 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A8 of surface 2 is printed as 4.87992E-08. Taken as 1.87992E-08: real rays then reach an image
  height of 3.84 mm at all three positions, as in the other examples, and the edge of the picture
  becomes sharp. With the printed number the height at the wide end is 3.73 mm and rays at the edge
  spread by 0.07 mm.
