# Miniature camera lens, 7 elements, 7.51 mm, f/2.6

- lens: US9507125B2/example-1
- source: US9507125B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.51
- f_number: 2.6
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.51 mm at f/2.6, with a half field of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.924 | 0.468 | 1.5438 / 55.57 | element 1, asphere |
| 2 | 7.251 | 0.256 | air | asphere |
| 3 | infinity | -0.06 | air | stop |
| 4 | 8.01 | 0.485 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -48.281 | 0.018 | air | asphere |
| 6 | 4.641 | 0.422 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 2.652 | 0.353 | air | asphere |
| 8 | 11.635 | 0.68 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -7.596 | 0.921 | air | asphere |
| 10 | -2.398 | 1.584 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -2.515 | 0.019 | air | asphere |
| 12 | 6.401 | 1.287 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 5.113 | 0.955 | air | asphere |
| 14 | -85.8141 | 1.051 | 1.6142 / 25.58 | element 7, asphere |
| 15 | 6.9862 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.985 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.681E-03 | -1.125E-03 | -2.547E-04 | 0 | 0 | 0 | 0 |
| 2 | 0 | -5.084E-03 | -3.401E-04 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 3.301E-03 | -3.268E-04 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 3.772E-03 | -2.025E-03 | -1.292E-03 | 3.58E-04 | 0 | 0 | 0 |
| 6 | -22.98 | -6.425E-03 | -9.035E-04 | -3.708E-05 | 1.654E-04 | 0 | 0 | 0 |
| 7 | -6.498 | -2.244E-03 | 7.244E-04 | 1.491E-04 | -4.066E-05 | 2.608E-05 | -3.572E-06 | 0 |
| 8 | 0 | 1.934E-03 | 8.028E-04 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 6.539E-03 | 2.18E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 1.499E-02 | -2.367E-05 | 1.447E-04 | 0 | 0 | 0 | 0 |
| 11 | -0.9155 | -3.441E-04 | 1.65E-04 | -5.051E-05 | 0 | 0 | 0 | 0 |
| 12 | 0 | -1.147E-02 | 1.505E-04 | -1.898E-05 | 0 | 0 | 0 | 0 |
| 13 | 0 | -8.992E-03 | -2.031E-05 | 6.071E-06 | -3.533E-07 | 0 | 0 | 0 |
| 14 | 0 | -7.734E-03 | 2.167E-04 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | -1.09E-02 | 4.282E-04 | -5.608E-06 | -2.129E-07 | 5.359E-09 | 1.491E-10 | -4.371E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.51 | mm | 0.03 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.2 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
