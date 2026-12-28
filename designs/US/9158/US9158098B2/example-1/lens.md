# Camera lens, 12 elements, 4.55 mm, f/3.88

- lens: US9158098B2/example-1
- source: US9158098B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.55
- f_number: 3.88
- half_field_deg: 41.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and zoom lens used in
image pickup apparatus". It has 12 elements and 8 aspheric surfaces. The focal length is 4.55 mm at
f/3.88, with a half field of 41.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.873 | 1 | 1.91082 / 35.25 | element 1 |
| 2 | 36.739 | 0.15 | air |  |
| 3 | 38.956 | 2.99 | 1.497 / 81.54 | element 2 |
| 4 | -2000 | 0.1 | air |  |
| 5 | 34.3 | 3.03 | 1.43875 / 94.93 | element 3 |
| 6 | 330.559 | 0.1 | air |  |
| 7 | 28.995 | 3.02 | 1.43875 / 94.93 | element 4 |
| 8 | 141.577 | 0.49 | air |  |
| 9 | -24.654 | 0.4 | 1.864 / 40.58 | element 5, asphere |
| 10 | 8.06 | 2.1 | air | asphere |
| 11 | -9.985 | 0.45 | 1.72916 / 54.68 | element 6 |
| 12 | 18.498 | 0.53 | air |  |
| 13 | 20.394 | 1.45 | 1.94595 / 17.98 | element 7 |
| 14 | -39.429 | 16.94 | air |  |
| 15 | infinity | 0.66 | air | stop |
| 16 | 6.685 | 2.61 | 1.58313 / 59.46 | element 8, asphere |
| 17 | -29.666 | 0.97 | air | asphere |
| 18 | 34.318 | 0.84 | 1.91082 / 35.25 | element 9 |
| 19 | 5.081 | 2.86 | 1.48749 / 70.23 | element 10 |
| 20 | -13.096 | 2.57 | air | asphere |
| 21 | 93.325 | 0.61 | 1.497 / 81.54 | element 11 |
| 22 | 11.774 | 2.48 | air | asphere |
| 23 | 28.818 | 1.56 | 1.4971 / 81.56 | element 12, asphere |
| 24 | -14.158 | 7.47 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 5.74403E-04 | -4.41207E-06 | -2.04129E-07 | 5.25599E-09 |
| 10 | 0 | 4.10529E-04 | 1.10341E-05 | -5.97778E-07 | 2.66856E-08 |
| 16 | 0 | -3.2165E-04 | -1.38221E-06 | -9.01321E-08 | 1.1236E-09 |
| 17 | 0 | 2.5531E-04 | -1.09852E-06 | 2.8959E-08 | 1.84211E-09 |
| 20 | 0 | -6.64184E-05 | -4.11923E-06 | 7.14519E-08 | -1.70739E-08 |
| 22 | 0 | -3.35472E-05 | 8.42006E-06 | -7.30402E-07 | 4.38207E-08 |
| 23 | 0 | -1.15495E-04 | 3.9379E-05 | -5.08278E-07 | 2.2822E-08 |
| 24 | 0 | 1.24798E-04 | 3.84628E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.55 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.05 deg | 3.39 | mm | 0.0678 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
