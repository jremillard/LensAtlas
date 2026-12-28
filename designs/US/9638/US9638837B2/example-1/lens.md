# Miniature camera lens, 5 elements, 2.94 mm, f/2.45

- lens: US9638837B2/example-1
- source: US9638837B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.45
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens including a lens with
convex surfaces facing each of an object and an image side". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.94 mm at f/2.45, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.112 | 0.38 | 1.544 / 55.57 | element 1, asphere |
| 3 | -8.04 | 0.024 | air | asphere |
| 4 | 8.036 | 0.23 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.399 | 0.226 | air | asphere |
| 6 | 9.949 | 0.275 | 1.544 / 55.57 | element 3, asphere |
| 7 | -7.04 | 0.255 | air | asphere |
| 8 | -1.778 | 0.253 | 1.544 / 55.57 | element 4, asphere |
| 9 | -1.934 | 0.293 | air | asphere |
| 10 | 1.564 | 0.54 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.03 | 0.2 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.489 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.815 | 1.548E-01 | -1.182E-01 | 5.371E-01 | -1.807E+00 | 8.084E-01 | 0 | 0 |
| 3 | 0 | 3.507E-01 | -8.403E-01 | -1.443E-01 | 1.266E+00 | -1.358E+00 | 0 | 0 |
| 4 | -88.67 | 2.943E-01 | -3.518E-01 | -9.307E-01 | 1.522E+00 | 1.342E+00 | -1.593E+00 | 0 |
| 5 | 0 | 4.286E-03 | 5.713E-01 | -9.793E-01 | 1.034E+00 | 5.561E-01 | -1.14E+00 | 0 |
| 6 | 84.1 | -2.086E-01 | 3.009E-01 | 2.408E-01 | 8.371E-01 | -1.491E+00 | 1.031E+00 | 0 |
| 7 | 61.64 | -2.05E-01 | 8.095E-02 | 1.647E-01 | -4.38E-01 | 7.269E-01 | 1.334E+00 | 0 |
| 8 | -0.5156 | 1.611E-01 | -7.54E-01 | 6.123E-01 | -4.285E-01 | -2.989E-01 | 6.738E-02 | -7.831E-01 |
| 9 | 1.065 | 3.864E-02 | 1.115E-01 | -1.838E-01 | 3.678E-02 | 2.443E-02 | 1.425E-02 | -2.402E-02 |
| 10 | -17.72 | -2.691E-01 | 1.118E-01 | -6.772E-03 | -5.525E-03 | -2.248E-03 | 2.855E-04 | 3.445E-04 |
| 11 | -6.093 | -1.678E-01 | 8.017E-02 | -3.22E-02 | 5.922E-03 | -3.741E-05 | -1.374E-04 | 1.76E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.82 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
