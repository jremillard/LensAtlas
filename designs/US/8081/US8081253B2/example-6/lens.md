# Zoom lens, 6 elements, 4.61 to 16.14 mm, f/2.89 to 6.01

- lens: US8081253B2/example-6
- source: US8081253B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 16.14
- f_number: 2.89 to 6.01
- half_field_deg: 40.12 to 12.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 5 aspheric surfaces. The focal length is 4.61 to 16.14 mm at
f/2.89 to 6.01, with a half field of 40.12 to 12.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.61 | 2.89 | 40.12 | 12.71 | 2.3 | 3.09 |
| 2 | 7.29 | 3.6 | 26.39 | 6.91 | 4.94 | 3.08 |
| 3 | 16.14 | 6.01 | 12.31 | 1.6 | 13.95 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -101.96 | 0.8 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 6.026 | 2.24 | air | asphere |
| 3 | 7.927 | 1.25 | 1.92286 / 18.9 | element 2 |
| 4 | 11.714 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.32 | 1.61 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -11.28 | 0.1 | air | asphere |
| 8 | 5.926 | 1.5 | 1.92286 / 18.9 | element 4 |
| 9 | 2.876 | d9 | air |  |
| 10 | -10 | 0.8 | 1.497 / 81.61 | element 5 |
| 11 | -11.321 | 0.1 | air |  |
| 12 | -44.614 | 1.56 | 1.497 / 81.61 | element 6 |
| 13 | -7.436 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.19304E-04 | -1.59914E-05 | -2.00653E-07 | 7.26801E-09 |
| 2 | 0.576 | 4.20396E-04 | 1.23717E-05 | -1.88963E-06 | -4.69727E-08 |
| 6 | -2.144 | 8.73053E-04 | -4.2815E-05 | -1.50232E-05 | -2.57889E-06 |
| 7 | 0 | -3.19558E-04 | 5.83092E-05 | -3.9748E-05 | 0 |
| 13 | -6.15 | -1.0491E-03 | 4.05974E-05 | -8.82329E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.12 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 7.29 | mm | 0.0292 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 16.14 | mm | 0.0646 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
