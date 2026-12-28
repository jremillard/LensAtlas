# Miniature camera lens, 6 elements, 3.057 mm, f/2.21

- lens: US9804364B2/example-7
- source: US9804364B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.057
- f_number: 2.21
- half_field_deg: 43.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 3.057 mm at f/2.21, with a half field of 43.7 degrees.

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
- Half field: 43.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.778 | 0.419 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -3.966 | 0.063 | air | asphere |
| 3 | infinity | -0.021 | air | stop |
| 4 | 4.66 | 0.53 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -2.607 | 0.02 | air | asphere |
| 6 | 2.678 | 0.28 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 1.305 | 0.376 | air | asphere |
| 8 | 3.858 | 0.33 | 1.6349 / 23.97 | element 4, asphere |
| 9 | 2.969 | 0.204 | air | asphere |
| 10 | -3.95 | 0.81 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -0.829 | 0.04 | air | asphere |
| 12 | 3.17 | 0.544 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 0.8 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.442 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.049E-02 | 4.012E-02 | -7.967E-03 | 0 | 0 | 0 | 0 |
| 2 | 0 | 5.188E-02 | -5.692E-02 | 8.272E-02 | 0 | 0 | 0 | 0 |
| 4 | 0 | 7.33E-02 | -1.868E-01 | 1.472E-01 | -8.557E-02 | 0 | 0 | 0 |
| 5 | 5.347 | 4.688E-02 | -2.166E-01 | 2.501E-01 | -7.62E-02 | 0 | 0 | 0 |
| 6 | 0 | -1.27E-01 | -1.469E-02 | -8.568E-02 | 2.791E-01 | -1.411E-01 | 0 | 0 |
| 7 | -3.2 | -4.689E-02 | 1.525E-01 | -2.825E-01 | 2.719E-01 | -9.551E-02 | 0 | 0 |
| 8 | 0 | -1.515E-01 | 3.233E-02 | 1.235E-01 | -1.066E-01 | 2.51E-02 | 0 | 0 |
| 9 | 0 | -1.171E-01 | 2.544E-02 | 1.067E-02 | -5.353E-03 | -2.398E-04 | 0 | 0 |
| 10 | 0 | 8.962E-02 | 7.062E-04 | -4.232E-02 | 2.859E-02 | -5.762E-03 | 0 | 0 |
| 11 | -3.588 | -1.249E-01 | 1.184E-01 | -7.326E-02 | 4.326E-02 | -9.553E-03 | -7.067E-04 | 3.237E-04 |
| 12 | 0 | -1.304E-01 | 2.693E-02 | -1.936E-03 | 1.247E-04 | -6.613E-05 | 1.617E-05 | -1.479E-06 |
| 13 | -4.866 | -7.24E-02 | 2.626E-02 | -8.132E-03 | 1.645E-03 | -1.892E-04 | 9.21E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.057 | mm | 0.0122 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.7 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
