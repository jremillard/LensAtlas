# Zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-5
- source: US9588324B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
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
same". It has 13 elements and 7 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.89 to 16.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 7.82 | 8.82 | 5.06 | 0.5 |
| 2 | 21 | 2.2 | 27.46 | 9.21 | 4.71 | 4.7 | 3.77 | 6.5 |
| 3 | 35.71 | 2.42 | 16.805 | 13.74 | 3.5 | 0.85 | 1.93 | 17.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.222 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 38.174 | 5.51 | 1.72916 / 54.68 | element 2 |
| 3 | 497.836 | d3 | air |  |
| 4 | 328.273 | 0.7 | 1.8061 / 40.92 | element 3 |
| 5 | 14.018 | 5.32 | air |  |
| 6 | 77.529 | 0.7 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 22.181 | 0.9 | air | asphere |
| 8 | 29.124 | 2.84 | 1.94595 / 17.98 | element 5 |
| 9 | -656.103 | d9 | air |  |
| 10 | -16.079 | 0.7 | 1.85135 / 40.1 | element 6, asphere |
| 11 | -33.5 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 20.113 | 7 | 1.7432 / 49.34 | element 7, asphere |
| 14 | -32.515 | 1.75 | air | asphere |
| 15 | 24.856 | 6.15 | 1.59201 / 67.02 | element 8 |
| 16 | -17.819 | 0.7 | 1.92286 / 20.88 | element 9 |
| 17 | -188.178 | 2.95 | air |  |
| 18 | -70.65 | 0.7 | 1.85135 / 40.1 | element 10 |
| 19 | 14.828 | 6.24 | 1.58313 / 59.38 | element 11 |
| 20 | -17.279 | d20 | air | asphere |
| 21 | -35.139 | 2.94 | 1.94595 / 17.98 | element 12 |
| 22 | -17.515 | 1.99 | air |  |
| 23 | -13.833 | 0.8 | 1.85135 / 40.1 | element 13 |
| 24 | -67.837 | d24 | air | asphere |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -2.81467E-05 | 3.09834E-07 | -9.63665E-10 |
| 7 | 0 | -4.86669E-05 | 3.31061E-07 | -1.34659E-09 |
| 10 | 0 | 1.1573E-05 | 2.74006E-08 | 0 |
| 13 | 0 | -1.70391E-05 | 3.30338E-08 | -7.73732E-11 |
| 14 | 0 | 2.69949E-05 | -2.00715E-08 | 0 |
| 20 | 0 | 9.98703E-05 | 2.72487E-08 | 2.46088E-09 |
| 24 | 0 | -5.1523E-05 | 6.99408E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 21 | mm | 0.084 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
