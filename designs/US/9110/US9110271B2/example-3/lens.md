# Miniature camera lens, 7 elements, 6.78 mm, f/2.41

- lens: US9110271B2/example-3
- source: US9110271B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.78
- f_number: 2.41
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.78 mm at f/2.41, with a half field of 41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 5.019 | 0.774 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -6.745 | 0.068 | air | asphere |
| 4 | 8.549 | 0.532 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 3.069 | 0.7 | air | asphere |
| 6 | 286.557 | 0.886 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -8.403 | 0.053 | air | asphere |
| 8 | 7.117 | 0.6 | 1.6349 / 23.97 | element 4, asphere |
| 9 | 5.614 | 0.651 | air | asphere |
| 10 | -3.969 | 1.097 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -1.906 | 0.053 | air | asphere |
| 12 | 11.711 | 0.67 | 1.6349 / 23.97 | element 6, asphere |
| 13 | 4.996 | 0.529 | air | asphere |
| 14 | 6.2287 | 1.042 | 1.5346 / 56.16 | element 7, asphere |
| 15 | 2.4479 | 0.8 | air | asphere |
| 16 | infinity | 0.3 | 1.564 / 51.3 |  |
| 17 | infinity | 0.641 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.763E-03 | -3.872E-03 | 4.45E-04 | -1.92E-04 | 0 | 0 | 0 |
| 3 | 0 | 6.959E-03 | -5.264E-03 | 4.64E-04 | -8.594E-05 | 0 | 0 | 0 |
| 4 | 0 | -3.606E-03 | 5.475E-03 | -1.164E-03 | 1.225E-04 | 0 | 0 | 0 |
| 5 | 0 | -2.401E-02 | 9.046E-03 | -1.964E-03 | 1.736E-04 | 0 | 0 | 0 |
| 6 | 0 | 1.186E-03 | -2.126E-03 | 4.475E-05 | 0 | 0 | 0 | 0 |
| 7 | 0 | 8.779E-03 | -2.563E-03 | -1.037E-04 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.347E-02 | 9.691E-04 | -1.584E-04 | -5.195E-06 | 0 | 0 | 0 |
| 9 | 0 | -1.794E-02 | 1.66E-03 | -1.751E-04 | 6.551E-06 | 0 | 0 | 0 |
| 10 | 0 | 5.886E-04 | 1.859E-03 | -3.802E-05 | -4.465E-06 | 0 | 0 | 0 |
| 11 | -2.633 | -1.181E-02 | 1.9E-03 | 1.326E-04 | -1.209E-05 | -8.523E-07 | 5.879E-08 | 0 |
| 12 | 0 | 4.673E-04 | -6.221E-04 | 1.822E-05 | -2.795E-06 | 1.742E-07 | 0 | 0 |
| 13 | 0 | -5.65E-03 | -1.948E-04 | 9.028E-06 | -1.947E-07 | 2.122E-08 | -8.13E-10 | 0 |
| 14 | 0 | -1.406E-02 | 5.627E-04 | 6.413E-06 | -9.378E-07 | 1.374E-08 | 2.642E-10 | -5.954E-12 |
| 15 | -5.411 | -8.527E-03 | 4.941E-04 | -2.174E-05 | 5.371E-07 | -5.955E-09 | 3.567E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.78 | mm | 0.0271 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.1 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
