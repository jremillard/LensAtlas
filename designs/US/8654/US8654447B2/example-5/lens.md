# Zoom lens, 11 elements, 5.13 to 27.71 mm, f/3.8 to 6

- lens: US8654447B2/example-5
- source: US8654447B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 27.71
- f_number: 3.8 to 6
- half_field_deg: 40.58 to 7.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image stabilization zoom lens". It has 11
elements and 8 aspheric surfaces. The focal length is 5.13 to 27.71 mm at f/3.8 to 6, with a half
field of 40.58 to 7.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.8 | 40.58 | 0.6 | 7.21 | 13.71 | 3.14 | 1.93 |
| 2 | 12 | 4.6 | 17.25 | 4.79 | 3.02 | 7.41 | 5.3 | 6.08 |
| 3 | 27.71 | 6 | 7.82 | 7.3 | 0.5 | 1.44 | 7.3 | 10.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.688 | 0.8 | 2.00178 / 19.32 | element 1 |
| 2 | 18.062 | 0.9 | air |  |
| 3 | infinity | 8.4 | 1.90366 / 31.31 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 13.524 | 2.41 | 1.85135 / 40.1 | element 2, asphere |
| 6 | -19.76 | d6 | air | asphere |
| 7 | -11.691 | 0.5 | 1.864 / 40.58 | element 3, asphere |
| 8 | 8.143 | 0.94 | air | asphere |
| 9 | -26.513 | 0.45 | 1.883 / 40.8 | element 4 |
| 10 | 10.984 | 1.07 | 1.92286 / 18.9 | element 5 |
| 11 | 150.986 | d11 | air |  |
| 12 | 14.107 | 1.06 | 1.6779 / 55.34 | element 6, asphere |
| 13 | -24.947 | 0.19 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 10.009 | 2.8 | 1.58913 / 61.25 | element 7, asphere |
| 16 | -9.42 | 0.54 | 1.84666 / 23.78 | element 8 |
| 17 | -14.973 | d17 | air |  |
| 18 | 24.934 | 0.5 | 2.00069 / 25.46 | element 9 |
| 19 | 4.813 | 1.98 | 1.4971 / 81.56 | element 10 |
| 20 | 11.187 | d20 | air | asphere |
| 21 | 38.472 | 2.4 | 1.91082 / 35.25 | element 11 |
| 22 | -14.89 | 3.38 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -7.67439E-05 | 4.10716E-07 | -7.43738E-09 | -6.37897E-10 |
| 6 | 0 | 7.87668E-05 | 8.34205E-07 | -2.04326E-08 | -1.97789E-10 |
| 7 | 0 | 6.39087E-04 | 6.64459E-06 | 8.5739E-08 | 0 |
| 8 | 0 | -1.77657E-04 | 6.69729E-06 | 2.82839E-06 | 0 |
| 12 | 0 | 7.99065E-04 | -2.28138E-05 | 1.39836E-05 | -3.21881E-07 |
| 13 | 0 | 9.51938E-04 | -7.71503E-06 | 1.16142E-05 | -8.07058E-08 |
| 15 | 0 | -1.89871E-04 | 5.37175E-07 | -7.5324E-08 | 1.11305E-09 |
| 20 | 0 | 5.33973E-04 | 2.31184E-05 | -1.24374E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 27.71 | mm | 0.111 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
