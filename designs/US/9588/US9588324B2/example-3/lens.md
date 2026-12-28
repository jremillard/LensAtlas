# Zoom lens, 14 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-3
- source: US9588324B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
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
same". It has 14 elements and 7 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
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

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 4.98 | 9 | 3.85 | 0.5 |
| 2 | 21.04 | 2.2 | 27.54 | 7.92 | 4.02 | 4.42 | 2.62 | 6.79 |
| 3 | 35.71 | 2.42 | 16.805 | 12.94 | 3.5 | 0.85 | 1.18 | 17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.45 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 29.642 | 7 | 1.72916 / 54.68 | element 2 |
| 3 | 354.834 | d3 | air |  |
| 4 | -765.284 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 12.891 | 5.87 | air | asphere |
| 6 | -175.111 | 0.7 | 1.83481 / 42.71 | element 4 |
| 7 | 31.739 | 2.97 | 1.94595 / 17.98 | element 5 |
| 8 | -68.081 | d8 | air |  |
| 9 | -16 | 0.7 | 1.85135 / 40.1 | element 6, asphere |
| 10 | -33.17 | d10 | air |  |
| 11 | 20.906 | 7 | 1.7432 / 49.34 | element 7, asphere |
| 12 | -31.117 | 1 | air | asphere |
| 13 | infinity | 1 | air | stop |
| 14 | 21.835 | 6.37 | 1.58313 / 59.38 | element 8 |
| 15 | -17.045 | 0.7 | 1.92286 / 20.88 | element 9 |
| 16 | 105.958 | 2 | air |  |
| 17 | 228.68 | 0.7 | 1.85135 / 40.1 | element 10 |
| 18 | 18.365 | 7 | 1.58313 / 59.38 | element 11 |
| 19 | -17.817 | d19 | air | asphere |
| 20 | -23.878 | 2.17 | 1.94595 / 17.98 | element 12 |
| 21 | -17.364 | 1.38 | air |  |
| 22 | -44.133 | 1.8 | 1.63493 / 23.89 | element 13 |
| 23 | -20.479 | 1.45 | air |  |
| 24 | -14.131 | 0.8 | 1.85135 / 40.1 | element 14 |
| 25 | -444.327 | d25 | air | asphere |
| 26 | infinity | 4 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.43727E-05 | -2.40711E-08 | -3.26811E-12 |
| 5 | 0 | -5.05278E-06 | 5.19509E-08 | 0 |
| 9 | 0 | 1.50774E-05 | 8.87157E-08 | 0 |
| 11 | 0 | -1.13991E-05 | 1.73714E-08 | -5.50513E-11 |
| 12 | 0 | 2.89195E-05 | -3.42677E-08 | 0 |
| 19 | 0 | 1.2554E-04 | 6.48662E-08 | 8.52262E-10 |
| 25 | 0 | -6.78469E-05 | 1.24765E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 21.04 | mm | 0.0842 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
