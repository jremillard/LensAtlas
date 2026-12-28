# Miniature camera lens, 5 elements, 3.21 mm, f/2.5

- lens: US9134506B2/example-4
- source: US9134506B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.5
- half_field_deg: 42.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.21 mm at f/2.5, with a half field of 42.7 degrees.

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
- Half field: 42.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.177 | 0.434 | 1.544 / 55.6 | element 1, asphere |
| 3 | -12.862 | 0.028 | air | asphere |
| 4 | -4.401 | 0.25 | 1.638 / 23.3 | element 2, asphere |
| 5 | 5.038 | 0.203 | air | asphere |
| 6 | 5.616 | 0.341 | 1.535 / 56.1 | element 3, asphere |
| 7 | 4.858 | 0.232 | air | asphere |
| 8 | -2.967 | 0.371 | 1.544 / 55.6 | element 4, asphere |
| 9 | -0.986 | 0.444 | air | asphere |
| 10 | -4.108 | 0.277 | 1.544 / 55.6 | element 5, asphere |
| 11 | 1.332 | 0.2 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.629 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.9963 | 2.147E-02 | -1.055E-01 | 1.377E-01 | -1.386E+00 | 0 | 0 | 0 |
| 3 | 0 | -7.605E-02 | -1.713E-01 | 6.746E-03 | -1.043E+00 | 1.136E+00 | 0 | 0 |
| 4 | 0 | 2.247E-01 | 2.315E-01 | -2.535E-01 | -9.557E-01 | 2.582E+00 | 0 | 0 |
| 5 | 0 | 2.898E-01 | 4.143E-01 | -4.867E-01 | 2.994E-01 | 1.775E+00 | -1.444E+00 | 0 |
| 6 | 0 | -3.181E-01 | 1.64E-01 | 2.458E-01 | -2.798E-01 | -3.295E-01 | 1.067E-01 | 9.332E-01 |
| 7 | 4.184 | -1.953E-01 | -8.279E-02 | 6.384E-02 | -5.578E-02 | 5.403E-02 | 6.779E-02 | -6.472E-02 |
| 8 | -21.32 | 1.207E-01 | -1.586E-01 | -9.29E-02 | 5.435E-02 | -1.712E-02 | 1.238E-02 | 0 |
| 9 | -4.042 | 6.813E-03 | 1.551E-01 | -1.83E-01 | 8.572E-02 | -1.331E-02 | -3.064E-04 | 0 |
| 10 | 0 | -2.238E-01 | 7.239E-02 | 4.467E-04 | 4.196E-04 | -2.731E-04 | -1.032E-04 | 0 |
| 11 | -12.22 | -1.802E-01 | 8.827E-02 | -3.008E-02 | 5.054E-03 | -3.723E-04 | 4.251E-05 | -1.352E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.7 deg | 2.96 | mm | 0.0592 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
