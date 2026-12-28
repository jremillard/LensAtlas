# Miniature camera lens, 4 elements, 3 mm, f/2.2

- lens: US8773771B2/example-5
- source: US8773771B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.2
- half_field_deg: 37.57
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 4 elements and 7 aspheric surfaces. The focal length
is 3 mm at f/2.2, with a half field of 37.57 degrees.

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
- Half field: 37.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop |
| 2 | 2.227 | 0.79 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -1.464 | 0.05 | air | asphere |
| 4 | -3.35 | 0.39 | 1.58366 / 30.31 | element 2, asphere |
| 5 | 2.053 | 0.44 | air | asphere |
| 6 | -3.779 | 0.72 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -0.622 | 0.11 | air | asphere |
| 8 | -7.507 | 0.4 | 1.53368 / 55.9 | element 4 |
| 9 | 0.799 | 0.68 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.55 | -8.06882E-02 | -4.02224E-02 | -2.30828E-01 | 9.62003E-02 | -4.85076E-02 | 0 | 0 |
| 3 | -10.955 | -3.60275E-01 | 3.52684E-01 | -2.21528E-01 | -1.82257E-02 | 3.73561E-02 | 0 | 0 |
| 4 | -59.899 | -2.57936E-01 | 1.58385E-01 | 2.43965E-01 | -6.49317E-02 | -6.77801E-02 | 0 | 0 |
| 5 | -12.113 | 5.50624E-02 | -7.39045E-02 | 4.29937E-02 | 3.64779E-02 | -7.44165E-03 | 0 | 0 |
| 6 | -3.322 | -1.334E-01 | 3.47297E-01 | -2.79014E-01 | 7.23383E-02 | 4.71426E-03 | 3.67525E-03 | -5.69845E-03 |
| 7 | -3.229 | -2.91677E-01 | 3.37029E-01 | -1.06206E-01 | 1.36341E-02 | 8.08565E-04 | 1.30084E-04 | 2.18372E-04 |
| 9 | -7.06 | -8.10147E-02 | 2.17944E-02 | -4.95708E-03 | 4.16311E-04 | -4.94297E-06 | -9.4088E-07 | -1.31054E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.57 deg | 2.291 | mm | 0.0458 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
