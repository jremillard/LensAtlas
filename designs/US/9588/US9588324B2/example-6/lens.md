# Zoom lens, 12 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-6
- source: US9588324B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 35.71
- f_number: 1.8 to 2.42
- half_field_deg: 45.89 to 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 7 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.89 to 16.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 3.5 | 9.31 | 5.76 | 0.77 |
| 2 | 21.04 | 2.2 | 27.485 | 7.39 | 4.26 | 4.41 | 3.96 | 8.1 |
| 3 | 35.71 | 2.42 | 16.805 | 12.17 | 3.5 | 1.35 | 1.83 | 19.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.936 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 26.744 | 6.97 | 1.72916 / 54.68 | element 2 |
| 3 | 246.381 | d3 | air |  |
| 4 | 2438.306 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 12.762 | 5.83 | air | asphere |
| 6 | -75.676 | 0.7 | 1.85135 / 40.1 | element 4 |
| 7 | 25.739 | 3.27 | 1.94595 / 17.98 | element 5 |
| 8 | -51.365 | d8 | air |  |
| 9 | -16 | 0.7 | 1.85135 / 40.1 | element 6, asphere |
| 10 | -32.294 | d10 | air |  |
| 11 | 18.489 | 6.35 | 1.7432 / 49.34 | element 7, asphere |
| 12 | -27.46 | 1.31 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 248.146 | 0.7 | 1.92286 / 20.88 | element 8 |
| 15 | 15 | 3.75 | 1.58313 / 59.38 | element 9 |
| 16 | -264.844 | 6.57 | air |  |
| 17 | 74.11 | 3.99 | 1.53071 / 55.69 | element 10 |
| 18 | -16.014 | d18 | air | asphere |
| 19 | -29.733 | 1.94 | 1.92286 / 20.88 | element 11 |
| 20 | -21.084 | 2.98 | air |  |
| 21 | -21.736 | 0.8 | 1.85135 / 40.1 | element 12 |
| 22 | 88.298 | d22 | air | asphere |
| 23 | infinity | 4 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.55519E-05 | -2.0124E-08 | -1.9059E-11 |
| 5 | 0 | -9.23342E-06 | 4.57495E-08 | 0 |
| 9 | 0 | 1.42525E-05 | 8.2723E-08 | 0 |
| 11 | 0 | -3.61365E-05 | 7.84645E-08 | -2.68654E-10 |
| 12 | 0 | 4.68876E-05 | -3.50232E-08 | 0 |
| 18 | 0 | 9.79441E-05 | -8.38976E-08 | 1.3482E-09 |
| 22 | 0 | -3.65371E-05 | 1.20843E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 21.04 | mm | 0.0842 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
