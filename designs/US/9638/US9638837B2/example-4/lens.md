# Miniature camera lens, 5 elements, 2.96 mm, f/2.47

- lens: US9638837B2/example-4
- source: US9638837B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.47
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens including a lens with
convex surfaces facing each of an object and an image side". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.96 mm at f/2.47, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.127 | 0.371 | 1.544 / 55.57 | element 1, asphere |
| 3 | -8.495 | 0.024 | air | asphere |
| 4 | 11.125 | 0.23 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.469 | 0.201 | air | asphere |
| 6 | 7.08 | 0.309 | 1.544 / 55.57 | element 3, asphere |
| 7 | -5.825 | 0.324 | air | asphere |
| 8 | -1.735 | 0.316 | 1.544 / 55.57 | element 4, asphere |
| 9 | -2.06 | 0.211 | air | asphere |
| 10 | 1.561 | 0.54 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.017 | 0.18 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.894 | 1.501E-01 | -1.209E-01 | 5.423E-01 | -1.799E+00 | 7.787E-01 | 0 | 0 |
| 3 | 0 | 3.529E-01 | -8.35E-01 | -1.405E-01 | 1.269E+00 | -1.314E+00 | 0 | 0 |
| 4 | -94.17 | 2.921E-01 | -3.588E-01 | -9.356E-01 | 1.54E+00 | 1.432E+00 | -1.435E+00 | 0 |
| 5 | 0 | -8.868E-03 | 5.718E-01 | -9.592E-01 | 9.606E-01 | 1.948E-01 | -4.217E-01 | 0 |
| 6 | 72 | -2.101E-01 | 2.834E-01 | 2.162E-01 | 8.466E-01 | -1.489E+00 | 6.432E-01 | 0 |
| 7 | 50.51 | -1.949E-01 | 1.059E-01 | 1.976E-01 | -4.079E-01 | 7.447E-01 | 1.38E+00 | 0 |
| 8 | -0.3949 | 1.581E-01 | -7.94E-01 | 6.423E-01 | -3.926E-01 | -2.717E-01 | 1.151E-01 | -5.366E-01 |
| 9 | 1.131 | 3.46E-02 | 1.066E-01 | -1.839E-01 | 3.955E-02 | 2.668E-02 | 1.482E-02 | -2.354E-02 |
| 10 | -20.14 | -2.564E-01 | 1.139E-01 | -9.099E-03 | -7.088E-03 | -2.805E-03 | 2.194E-04 | 4.311E-04 |
| 11 | -6.199 | -1.603E-01 | 8.129E-02 | -3.247E-02 | 5.892E-03 | -2.741E-05 | -1.314E-04 | 2.717E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.82 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.2 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
