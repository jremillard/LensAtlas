# Zoom lens, 10 elements, 3.82 to 18.35 mm, f/3.64 to 5.83

- lens: US9304298B2/example-6
- source: US9304298B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.82 to 18.35
- f_number: 3.64 to 5.83
- half_field_deg: 45.17 to 10.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 9 aspheric surfaces. The focal length is 3.82 to 18.35 mm at f/3.64 to
5.83, with a half field of 45.17 to 10.57 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.82 | 3.64 | 45.17 | 0.45 | 9.52 | 5.5 | 2.4 | 1.05 |
| 2 | 8.37 | 5.33 | 22.855 | 4.04 | 5.93 | 1.73 | 3.89 | 3.33 |
| 3 | 18.35 | 5.83 | 10.575 | 9.07 | 0.9 | 0.9 | 4.8 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 2.001 / 29.13 | element 1 |
| 2 | 10.044 | 2.01 | air |  |
| 3 | infinity | 8.1 | 1.92286 / 20.88 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 12.083 | 2.79 | 1.61881 / 63.85 | element 2, asphere |
| 6 | -10.867 | d6 | air | asphere |
| 7 | -20.57 | 0.5 | 1.85075 / 40.16 | element 3, asphere |
| 8 | 4.688 | 1.2 | air | asphere |
| 9 | 23.358 | 1.77 | 1.84666 / 23.78 | element 4 |
| 10 | -7.982 | 0.5 | 1.8061 / 40.88 | element 5 |
| 11 | -49.61 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 6.353 | 2.25 | 1.61881 / 63.85 | element 6, asphere |
| 14 | -14.273 | 2.6 | air | asphere |
| 15 | 27.579 | 0.5 | 2.001 / 29.13 | element 7 |
| 16 | 4.1 | 3.17 | 1.51633 / 64.14 | element 8 |
| 17 | -9.55 | d17 | air |  |
| 18 | -12.193 | 0.4 | 1.8061 / 40.92 | element 9 |
| 19 | 7.703 | d19 | air |  |
| 20 | 10.352 | 3 | 1.53071 / 55.69 | element 10, asphere |
| 21 | -7.215 | 1.98 | air | asphere |
| 22 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.93 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.17729E-04 | -7.82163E-07 | 1.72488E-08 | -5.79768E-10 |
| 6 | 0 | 2.00799E-04 | -4.57801E-07 | 2.98894E-11 | 0 |
| 7 | 0 | -2.47459E-04 | -8.37207E-06 | -1.84912E-06 | 8.11537E-08 |
| 8 | 0 | -7.21815E-04 | 2.51719E-05 | -1.13482E-05 | 3.4361E-07 |
| 11 | 0 | -6.72712E-04 | -2.17526E-05 | 0 | 0 |
| 13 | 0 | -4.2577E-04 | -4.4644E-06 | 0 | 0 |
| 14 | 0 | 5.47621E-04 | -3.96883E-06 | 0 | 0 |
| 20 | 0 | 5.4364E-04 | -2.02382E-05 | 5.45259E-07 | 0 |
| 21 | 0 | 2.3639E-03 | -5.96731E-05 | 1.32792E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.82 | mm | 0.0153 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.17 deg, position 1 | 3.24 | mm | 0.0648 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 8.37 | mm | 0.0335 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.855 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 18.35 | mm | 0.0734 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.575 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
