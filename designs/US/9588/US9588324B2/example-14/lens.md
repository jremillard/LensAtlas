# Zoom lens, 14 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-14
- source: US9588324B2
- example: Example 14, TABLE-US-00014 in text.md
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
same". It has 14 elements and 8 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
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

| position | focal length | F-number | half field (deg) | d3 | d8 | d12 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 8 | 9.07 | 1.27 | 10 |
| 2 | 21.04 | 2.2 | 27.84 | 8.97 | 4.78 | 4.61 | 1.11 | 16.23 |
| 3 | 35.71 | 2.42 | 16.805 | 16.64 | 3.5 | 0.85 | 0.5 | 25.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.908 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 31.848 | 6.19 | 1.72916 / 54.68 | element 2 |
| 3 | 264.433 | d3 | air |  |
| 4 | 286.522 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 12.657 | 5.86 | air | asphere |
| 6 | -59.905 | 0.7 | 1.83481 / 42.71 | element 4 |
| 7 | 33.678 | 2.46 | 1.94595 / 17.98 | element 5 |
| 8 | -82.685 | d8 | air |  |
| 9 | -17 | 0.7 | 1.85135 / 40.1 | element 6, asphere |
| 10 | -86.064 | 0.5 | air |  |
| 11 | 116.906 | 1.56 | 1.90366 / 31.32 | element 7 |
| 12 | -73.18 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 18.074 | 6.66 | 1.7432 / 49.34 | element 8, asphere |
| 15 | -43.085 | 2.36 | air | asphere |
| 16 | 31.719 | 5.36 | 1.58313 / 59.38 | element 9 |
| 17 | -17.702 | 0.7 | 1.92286 / 20.88 | element 10 |
| 18 | 263.171 | 0.58 | air |  |
| 19 | -173.828 | 0.7 | 1.85135 / 40.1 | element 11 |
| 20 | 27.138 | 6.81 | 1.58313 / 59.38 | element 12 |
| 21 | -15.157 | d21 | air | asphere |
| 22 | -34.349 | 4.6 | 1.94595 / 17.98 | element 13 |
| 23 | -20.534 | 1.01 | air |  |
| 24 | -22.657 | 0.8 | 1.85135 / 40.1 | element 14, asphere |
| 25 | 327.601 | d25 | air | asphere |
| 26 | infinity | 4 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.48792E-05 | -1.30631E-08 | -3.69361E-11 |
| 5 | 0 | -7.2473E-06 | 1.0372E-07 | 0 |
| 9 | 0 | -4.15466E-06 | 1.45187E-08 | 0 |
| 14 | 0 | -1.00368E-05 | 1.36206E-09 | 6.60413E-11 |
| 15 | 0 | 3.34876E-05 | -2.98206E-08 | 0 |
| 21 | 0 | 1.58836E-04 | -4.7586E-07 | 4.52794E-09 |
| 24 | 0 | -8.26162E-05 | -2.59457E-07 | 0 |
| 25 | 0 | -1.24181E-04 | 2.75686E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 21.04 | mm | 0.0842 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
