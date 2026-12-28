# Zoom lens, 11 elements, 10.2 to 19.6 mm, f/4.08 to 5.77

- lens: US8169714B2/example-1
- source: US8169714B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.2 to 19.6
- f_number: 4.08 to 5.77
- half_field_deg: 49.95 to 29.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens system and image pickup
apparatus using the same". It has 11 elements and 5 aspheric surfaces. The focal length is 10.2 to
19.6 mm at f/4.08 to 5.77, with a half field of 49.95 to 29.25 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d20 |
|---|---|---|---|---|---|
| 1 | 10.2 | 4.08 | 49.95 | 20.494 | 21.136 |
| 2 | 19.6 | 5.77 | 29.25 | 1.5 | 34.866 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 285.432 | 2.5 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 9.344 | 6.995 | air | asphere |
| 3 | -30.289 | 1.9 | 1.5831 / 59.38 | element 2 |
| 4 | 146.911 | 1 | air | asphere |
| 5 | 21.72 | 3.405 | 1.8052 / 25.42 | element 3 |
| 6 | 198.439 | d6 | air |  |
| 7 | 223.185 | 1.94 | 1.55 / 50 | element 4 |
| 8 | -40.508 | 3.764 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 15.538 | 2.186 | 1.7787 / 41.84 | element 5 |
| 11 | 1391.478 | 0.2 | air |  |
| 12 | 149.497 | 4.062 | 1.4875 / 70.23 | element 6 |
| 13 | -29.117 | 0.9 | 1.9037 / 31.32 | element 7 |
| 14 | 14.259 | 5.564 | 1.497 / 81.54 | element 8 |
| 15 | -21.672 | 0.2 | air |  |
| 16 | -69.876 | 3.536 | 1.6129 / 37 | element 9 |
| 17 | -10.084 | 1.1 | 1.883 / 40.76 | element 10 |
| 18 | 25.64 | 0.364 | air |  |
| 19 | 21.011 | 5.2 | 1.5825 / 59.32 | element 11, asphere |
| 20 | -14.814 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 328.22 | 3.896E-05 | -2.457E-07 | 8.354E-10 | -1.221E-12 | 0 |
| 2 | -0.69 | -3.169E-05 | 1.95E-07 | -1.062E-08 | 7.114E-11 | -3.377E-13 |
| 4 | 0 | 8.043E-05 | 3.713E-07 | -4.692E-10 | 2.478E-11 | 0 |
| 19 | 0 | -8.389E-05 | 4.703E-07 | -3.63E-09 | 1.783E-11 | 0 |
| 20 | -0.863 | -1.149E-05 | -1.448E-07 | 3.639E-09 | -2.567E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 21.136 | mm | 0.0845 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.95 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 19.6 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.866 | mm | 0.139 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.25 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
