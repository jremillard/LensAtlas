# Zoom lens, 10 elements, 14.49 to 41.46 mm, f/3.63 to 5.78

- lens: US9823452B2/example-11
- source: US9823452B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 41.46
- f_number: 3.63 to 5.78
- half_field_deg: 39.99 to 14.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 7 aspheric surfaces. The focal length is 14.49 to 41.46 mm at f/3.63
to 5.78, with a half field of 39.99 to 14.93 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 14.49 | 3.63 | 39.995 | 6.67 | 6.97 | 4.21 | 1.93 |
| 2 | 23.16 | 4.6 | 26.38 | 4.55 | 4.28 | 2.74 | 9.09 |
| 3 | 41.46 | 5.78 | 14.93 | 4.59 | 1.5 | 2.05 | 22.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2726.891 | 0.9 | 1.90366 / 31.32 | element 1 |
| 2 | 15.819 | 2.69 | air |  |
| 3 | 27.627 | 1.5 | 1.63493 / 23.89 | element 2, asphere |
| 4 | 22.941 | 0.5 | air | asphere |
| 5 | 19.277 | 3.73 | 1.92286 / 18.9 | element 3 |
| 6 | 87.882 | d6 | air |  |
| 7 | -19.28 | 0.9 | 1.7432 / 49.34 | element 4, asphere |
| 8 | -184.609 | d8 | air |  |
| 9 | 10.299 | 3.44 | 1.55332 / 71.68 | element 5, asphere |
| 10 | -64.569 | 0.5 | air | asphere |
| 11 | 10.263 | 2.87 | 1.497 / 81.61 | element 6 |
| 12 | -121.831 | 1.85 | 1.92286 / 20.88 | element 7 |
| 13 | 27.398 | 2 | air |  |
| 14 | infinity | 2.29 | air | stop |
| 15 | 45.39 | 4.17 | 1.68893 / 31.07 | element 8, asphere |
| 16 | -5.5 | 0.9 | 1.883 / 40.76 | element 9 |
| 17 | -34.045 | d17 | air |  |
| 18 | -8.2 | 0.9 | 1.6935 / 53.21 | element 10 |
| 19 | -23.053 | d19 | air | asphere |
| 20 | infinity | 2.6 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.23995E-04 | 5.77691E-07 | 1.5253E-09 | 0 |
| 4 | 0 | -1.7502E-04 | 6.47788E-07 | 0 | 0 |
| 7 | 0 | -4.21206E-05 | 3.76411E-07 | 0 | 0 |
| 9 | 0 | -4.5521E-05 | -2.56087E-07 | 0 | 0 |
| 10 | 0 | 7.87123E-05 | 9.15992E-08 | 0 | 0 |
| 15 | 0 | -1.75655E-04 | -4.87369E-06 | 9.86936E-08 | -1.22946E-09 |
| 19 | 0 | -1.08708E-04 | -5.60085E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.49 | mm | 0.058 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.995 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 23.16 | mm | 0.0926 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 41.46 | mm | 0.166 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
