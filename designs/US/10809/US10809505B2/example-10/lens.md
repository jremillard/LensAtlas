# Zoom lens, 8 elements, 3.43 to 10.29 mm, f/2.86 to 4.4

- lens: US10809505B2/example-10
- source: US10809505B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 10.29
- f_number: 2.86 to 4.4
- half_field_deg: 58.21 to 20.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 8 aspheric surfaces. The focal length is 3.43 to 10.29 mm at f/2.86 to
4.4, with a half field of 58.21 to 20.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.43 | 2.86 | 58.21 | 22.4 | 2.4 | 4.49 |
| 2 | 5.94 | 3.46 | 34.845 | 9.5 | 5.49 | 4.89 |
| 3 | 10.29 | 4.4 | 20.36 | 1.51 | 11.89 | 3.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.733 | 1.4 | 1.72916 / 54.68 | element 1 |
| 2 | 10 | 6.61 | air |  |
| 3 | -17.996 | 1.4 | 1.51633 / 64.14 | element 2, asphere |
| 4 | 8.718 | 3.53 | air | asphere |
| 5 | 27.935 | 2.35 | 1.92119 / 23.96 | element 3 |
| 6 | -2989.658 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.813 | 1.72 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -47.682 | 1.83 | air | asphere |
| 10 | 106.097 | 0.85 | 1.90366 / 31.32 | element 5 |
| 11 | 5.099 | 2.18 | 1.497 / 81.61 | element 6 |
| 12 | -12.959 | d12 | air |  |
| 13 | -26.321 | 0.85 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 15.51 | d14 | air | asphere |
| 15 | 7.059 | 3.12 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -35.043 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.01689E-04 | -2.08978E-06 | 9.67597E-09 | 0 |
| 4 | 0 | -2.30002E-04 | -1.17596E-06 | -3.62207E-08 | 4.17707E-11 |
| 8 | 0 | -1.25673E-04 | 1.12861E-06 | 0 | 0 |
| 9 | 0 | 1.85728E-04 | 7.96554E-07 | 0 | 0 |
| 13 | 0 | 3.58699E-04 | 3.62811E-06 | 0 | 0 |
| 14 | 0 | 1.83054E-04 | 2.3246E-06 | 0 | 0 |
| 15 | 0 | -9.59014E-05 | 2.81248E-06 | 0 | 0 |
| 16 | 0 | 1.00937E-03 | 2.69905E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 58.21 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 5.94 | mm | 0.0238 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 10.29 | mm | 0.0412 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
