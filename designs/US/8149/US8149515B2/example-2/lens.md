# Zoom lens, 11 elements, 7.01 to 65.96 mm, f/3.1 to 5.18

- lens: US8149515B2/example-2
- source: US8149515B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.01 to 65.96
- f_number: 3.1 to 5.18
- half_field_deg: 29.4 to 3.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 7.01 to 65.96 mm at f/3.1 to
5.18, with a half field of 29.4 to 3.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.01 | 3.1 | 29.4 | 0.6 | 10.35 | 17.12 | 13.24 | 6.36 |
| 2 | 21.57 | 3.89 | 10.2 | 6.72 | 4.22 | 7.3 | 20.99 | 8.39 |
| 3 | 65.96 | 5.18 | 3.37 | 10.64 | 0.3 | 1.8 | 33.03 | 1.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.884 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 20.833 | 5.47 | 1.59201 / 67 | element 2 |
| 3 | -277.257 | 0.05 | air |  |
| 4 | 20.346 | 3.2 | 1.7725 / 49.6 | element 3 |
| 5 | 100.018 | d5 | air |  |
| 6 | 106.955 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 8.569 | 3.48 | air |  |
| 8 | -14.591 | 0.55 | 1.883 / 40.8 | element 5 |
| 9 | 21.803 | 0.16 | air |  |
| 10 | 16.325 | 1.93 | 2.14352 / 17.8 | element 6, asphere |
| 11 | 377.967 | d11 | air |  |
| 12 | infinity | 8.5 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 8.183 | 2.76 | 1.6935 / 53.2 | element 7, asphere |
| 15 | -156.084 | 0.59 | air |  |
| 16 | infinity | 0.61 | air |  |
| 17 | 150.002 | 0.7 | 1.8061 / 33.3 | element 8 |
| 18 | 7.604 | 1.56 | air |  |
| 19 | infinity | 0.88 | air | stop |
| 20 | 17.059 | 1.93 | 1.497 / 81.6 | element 9, asphere |
| 21 | -27.419 | d21 | air |  |
| 22 | 17.766 | 2.71 | 1.6935 / 53.2 | element 10, asphere |
| 23 | -25.209 | 0.6 | 1.84666 / 23.8 | element 11 |
| 24 | -296.53 | d24 | air |  |
| 25 | infinity | 0.31 | 1.54427 / 70.6 |  |
| 26 | infinity | 0.5 | 1.494 / 75 |  |
| 27 | infinity | 0.4 | air |  |
| 28 | infinity | 0.5 | 1.49831 / 65.1 |  |
| 29 | infinity | 0.74 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.683889 | -1.74588E-05 | 9.12125E-08 | -1.91282E-08 | 2.60759E-10 |
| 14 | -0.325539 | -3.65995E-05 | -4.25045E-07 | 8.37541E-10 | 0 |
| 20 | -1.63218 | -3.18974E-05 | 2.69537E-06 | -2.51783E-07 | 8.9954E-09 |
| 22 | 0.187341 | 1.91454E-05 | -3.21895E-08 | 7.8414E-09 | -1.51657E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.01 | mm | 0.028 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.74 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.4 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 21.57 | mm | 0.0863 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.74 | mm | 0.0108 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 65.96 | mm | 0.264 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.74 | mm | 0.033 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_1` (calculated 0.728561): printed back focus 0.74 for all positions; the
  table gives 0.729.
- **Doubtful value** `ih_1` (calculated 3.63859): the printed height is that without distortion.
