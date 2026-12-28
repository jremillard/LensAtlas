# Zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-11
- source: US9588324B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 35.71
- f_number: 1.8 to 2.42
- half_field_deg: 45.89 to 16.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 7 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.89 to 16.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 5.66 | 8.83 | 5.91 | 0.5 |
| 2 | 21.04 | 2.2 | 27.8 | 7.51 | 4.01 | 4.28 | 4.34 | 7.57 |
| 3 | 35.71 | 2.42 | 16.885 | 13.33 | 3.5 | 0.85 | 2.2 | 19.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.447 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 32.825 | 6.11 | 1.72916 / 54.68 | element 2 |
| 3 | 338.148 | d3 | air |  |
| 4 | 151.424 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 12.784 | 5.56 | air | asphere |
| 6 | 2001.102 | 0.7 | 1.83481 / 42.71 | element 4 |
| 7 | 24.98 | 2.87 | 1.94595 / 17.98 | element 5 |
| 8 | -206.033 | d8 | air |  |
| 9 | -16.048 | 0.7 | 1.85135 / 40.1 | element 6, asphere |
| 10 | -33.37 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 19.596 | 6.67 | 1.7432 / 49.34 | element 7, asphere |
| 13 | -31.442 | 1.72 | air | asphere |
| 14 | 35.539 | 5.59 | 1.58313 / 59.38 | element 8 |
| 15 | -16.056 | 0.7 | 1.92286 / 20.88 | element 9 |
| 16 | -466.91 | 3.62 | air |  |
| 17 | -225.182 | 0.7 | 1.85135 / 40.1 | element 10 |
| 18 | 29.127 | 4.46 | 1.58313 / 59.38 | element 11 |
| 19 | -17.634 | d19 | air | asphere |
| 20 | -28.396 | 2.54 | 1.94595 / 17.98 | element 12 |
| 21 | -17.821 | 3.24 | air |  |
| 22 | -14.575 | 0.8 | 1.85135 / 40.1 | element 13 |
| 23 | -58.395 | d23 | air | asphere |
| 24 | infinity | 4 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 8.34146E-06 | -1.00017E-08 | -4.26973E-11 |
| 5 | 0 | -1.35875E-06 | 9.16672E-08 | 0 |
| 9 | 0 | 2.00032E-05 | 7.65388E-08 | 0 |
| 12 | 0 | -1.70494E-05 | 4.69254E-08 | -8.85739E-11 |
| 13 | 0 | 3.29567E-05 | -3.76456E-08 | 0 |
| 19 | 0 | 8.88706E-05 | 1.05712E-07 | 2.16724E-09 |
| 23 | 0 | -3.81725E-05 | 4.56495E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 21.04 | mm | 0.0842 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
