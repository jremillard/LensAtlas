# Zoom lens, 17 elements, 16.49 to 33.94 mm, f/2.91

- lens: US9217851B2/example-2
- source: US9217851B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.49 to 33.94
- f_number: 2.91
- half_field_deg: 52.69 to 32.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 17 elements and 5 aspheric surfaces. The focal length is 16.49 to 33.94 mm at
f/2.91, with a half field of 52.69 to 32.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d23 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.49 | 2.91 | 52.69 | 29.62 | 10.71 | 1 | 10.1 | 39.454219 |
| 2 | 23.7 | 2.91 | 42.39 | 12.8 | 9.98 | 6.19 | 4.91 | 48.765287 |
| 3 | 33.94 | 2.91 | 32.51 | 1.99 | 5.36 | 10.11 | 0.98 | 65.236082 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.061 | 3.6 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 18.775 | 10.57 | air | asphere |
| 3 | 1058.296 | 2.6 | 1.854 / 40.4 | element 2, asphere |
| 4 | 68.022 | 8.64 | air | asphere |
| 5 | -47.914 | 1.7 | 1.816 / 46.6 | element 3 |
| 6 | 1591.821 | 0.15 | air |  |
| 7 | 71.381 | 6.86 | 1.76182 / 26.5 | element 4 |
| 8 | -86.077 | d8 | air |  |
| 9 | 247.846 | 2.76 | 1.91082 / 35.3 | element 5 |
| 10 | -132.691 | 0.15 | air |  |
| 11 | 78.424 | 1.3 | 1.80809 / 22.8 | element 6 |
| 12 | 22.742 | 8.16 | 1.69895 / 30.1 | element 7 |
| 13 | 2407.764 | d13 | air |  |
| 14 | 43.534 | 1.4 | 1.84666 / 23.9 | element 8 |
| 15 | 27.861 | 9.26 | 1.48749 / 70.2 | element 9 |
| 16 | -54.039 | d16 | air |  |
| 17 | infinity | 2.36 | air | stop |
| 18 | -227.039 | 1.25 | 1.91082 / 35.3 | element 10 |
| 19 | 81.866 | 3.14 | air |  |
| 20 | -36.296 | 1 | 1.7725 / 49.6 | element 11 |
| 21 | 34.161 | 4.9 | 1.80809 / 22.8 | element 12 |
| 22 | -154.966 | 1 | air |  |
| 23 | infinity | d23 | air |  |
| 24 | 30.92 | 7.56 | 1.43875 / 94.9 | element 13 |
| 25 | -73.302 | 0.15 | air |  |
| 26 | 42.823 | 1.4 | 1.883 / 40.8 | element 14 |
| 27 | 21.224 | 15.56 | 1.497 / 81.5 | element 15 |
| 28 | -23.116 | 1.6 | 1.854 / 40.4 | element 16 |
| 29 | -65.384 | 0.94 | air | asphere |
| 30 | -54.664 | 3.55 | 1.48749 / 70.2 | element 17 |
| 31 | -30.624 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 25.5273 | 9.46075E-07 | 1.74787E-09 | -3.10852E-13 | -1.9799E-16 |
| 2 | -1.32889 | -3.50901E-06 | -5.21122E-09 | -2.85662E-11 | 3.08407E-14 |
| 3 | -24871.4 | -7.71603E-06 | 6.08601E-09 | 1.27414E-11 | -1.40967E-14 |
| 4 | 10.6865 | 2.69825E-06 | 2.90854E-08 | 5.40256E-11 | -8.7056E-14 |
| 29 | 5.47709 | 8.99092E-06 | 3.22048E-09 | 4.88293E-12 | 2.48336E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.49 | mm | 0.066 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.46 | mm | 0.158 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 23.7 | mm | 0.0948 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.77 | mm | 0.195 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 33.94 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.23 | mm | 0.261 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
