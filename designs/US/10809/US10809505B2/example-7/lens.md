# Zoom lens, 8 elements, 3.43 to 12 mm, f/2.51 to 4.22

- lens: US10809505B2/example-7
- source: US10809505B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 12
- f_number: 2.51 to 4.22
- half_field_deg: 67.16 to 17.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 10 aspheric surfaces. The focal length is 3.43 to 12 mm at f/2.51 to
4.22, with a half field of 67.16 to 17.64 degrees. The table gives 3 positions.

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
| 1 | 3.43 | 2.51 | 67.16 | 23.24 | 2.52 | 3.95 |
| 2 | 6.42 | 3.09 | 33.335 | 8.98 | 6.65 | 3.69 |
| 3 | 12 | 4.22 | 17.645 | 1.5 | 13.91 | 3.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.498 | 1.4 | 1.72916 / 54.68 | element 1 |
| 2 | 10 | 6.04 | air |  |
| 3 | -28.721 | 1.6 | 1.53071 / 55.69 | element 2, asphere |
| 4 | 8.7 | 2.79 | air | asphere |
| 5 | 31.921 | 2.45 | 1.63493 / 23.89 | element 3, asphere |
| 6 | -69.187 | d6 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.489 | 3.04 | 1.854 / 40.39 | element 4, asphere |
| 9 | 24.742 | 0.87 | air | asphere |
| 10 | 15.833 | 0.85 | 2.001 / 29.13 | element 5 |
| 11 | 5.017 | 2.95 | 1.497 / 81.61 | element 6 |
| 12 | -12.873 | d12 | air |  |
| 13 | 7.997 | 0.85 | 1.63493 / 23.89 | element 7, asphere |
| 14 | 5.4 | d14 | air | asphere |
| 15 | -15.529 | 2.58 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -6.005 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -2.76663E-05 | -2.34322E-07 |
| 4 | -2.241 | 6.93114E-05 | 3.90561E-07 |
| 5 | 0 | -1.43731E-04 | -5.92569E-07 |
| 6 | 0 | -1.71791E-04 | -1.00157E-06 |
| 8 | 0 | -4.00937E-05 | 5.29683E-07 |
| 9 | 0 | 3.15199E-04 | 1.759E-06 |
| 13 | 0 | 2.4926E-03 | -5.04733E-05 |
| 14 | 0 | 3.91856E-03 | 5.55756E-06 |
| 15 | 0 | 2.18143E-03 | -4.7844E-05 |
| 16 | 0 | 2.96696E-03 | -7.94123E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 67.16 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 6.42 | mm | 0.0257 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 12 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
