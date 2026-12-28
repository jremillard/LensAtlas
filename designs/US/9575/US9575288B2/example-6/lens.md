# Miniature camera lens, 5 elements, 2.95 mm, f/2.04

- lens: US9575288B2/example-6
- source: US9575288B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 2.04
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.95 mm at f/2.04, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.198 | air | stop |
| 2 | 1.266 | 0.521 | 1.544 / 55.57 | element 1, asphere |
| 3 | -3.863 | 0.017 | air | asphere |
| 4 | 7.385 | 0.19 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.287 | 0.321 | air | asphere |
| 6 | 6.63 | 0.407 | 1.535 / 56.16 | element 3, asphere |
| 7 | 6.572 | 0.217 | air | asphere |
| 8 | -4.918 | 0.473 | 1.535 / 56.16 | element 4, asphere |
| 9 | -0.73 | 0.13 | air | asphere |
| 10 | -7.855 | 0.383 | 1.535 / 56.16 | element 5, asphere |
| 11 | 0.862 | 0.264 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.488 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.687 | 2.313E-01 | -2.649E-01 | 5.908E-01 | -7.179E-01 | 0 | 0 | 0 |
| 3 | 0 | 3.459E-01 | -3.524E-01 | -6.876E-01 | 6.755E-01 | 0 | 0 | 0 |
| 4 | 0 | 3.157E-02 | 7.744E-01 | -2.919E+00 | 2.589E+00 | -6.191E-02 | 0 | 0 |
| 5 | -4.153 | -8.522E-02 | 1.202E+00 | -2.339E+00 | 1.767E+00 | 1.229E-01 | 0 | 0 |
| 6 | 0 | -2.708E-01 | 1.461E-01 | 1.127E-01 | -7.602E-02 | 1.184E-01 | 0 | 0 |
| 7 | 0 | -1.942E-01 | -6.385E-02 | -1.099E-01 | -4.048E-02 | 2.1E-01 | 0 | 0 |
| 8 | 0 | 1.043E-01 | -1.651E-01 | 4.116E-02 | -3.319E-01 | 2.415E-01 | 0 | 0 |
| 9 | -4.565 | -2.657E-01 | 6.398E-01 | -7.263E-01 | 4.704E-01 | -1.497E-01 | 1.482E-02 | 8.389E-04 |
| 10 | 0 | -2.677E-01 | 1.515E-01 | -5.736E-03 | -9.097E-03 | -1.485E-03 | 1.584E-03 | -2.29E-04 |
| 11 | -8.364 | -2.259E-01 | 1.642E-01 | -9E-02 | 2.871E-02 | -4.727E-03 | 1.952E-04 | 3.103E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.89 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.6 deg | 2.29 | mm | 0.0458 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
