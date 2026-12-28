# Miniature camera lens, 5 elements, 4.17 mm, f/2.2

- lens: US9798116B2/example-2
- source: US9798116B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 2.2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 4.17 mm at f/2.2, with a
half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.213 | air | stop |
| 2 | 2.014 | 0.514 | 1.544 / 55.57 | element 1, asphere |
| 3 | -37.346 | 0.085 | air | asphere |
| 4 | 2.559 | 0.22 | 1.639 / 23.23 | element 2, asphere |
| 5 | 1.583 | 0.126 | air | asphere |
| 6 | infinity | 0.228 | 1.535 / 55.66 | asphere |
| 7 | infinity | 0.334 | air | asphere |
| 8 | 88.859 | 0.367 | 1.544 / 55.57 | element 3, asphere |
| 9 | -2.873 | 0.38 | air | asphere |
| 10 | -0.837 | 0.339 | 1.639 / 23.23 | element 4, asphere |
| 11 | -1.177 | 0.135 | air | asphere |
| 12 | 2.208 | 1.135 | 1.544 / 55.57 | element 5, asphere |
| 13 | 1.813 | 0.54 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.546 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.708E-03 | 2.061E-02 | -5.672E-02 | -5.036E-03 | 9.875E-02 | -7.472E-02 | 0 |
| 3 | 0 | -7.268E-02 | 1.205E-01 | -9.474E-02 | -1.517E-02 | 5.516E-02 | -4.466E-02 | 0 |
| 4 | -29.37 | -1.446E-01 | 8.857E-02 | 4.803E-02 | -1.294E-01 | 8.495E-03 | 1.541E-02 | 0 |
| 5 | -9.649 | -5.982E-02 | -2.712E-02 | 1.415E-01 | -2.241E-01 | 1.327E-01 | -2.451E-02 | 0 |
| 6 | 0 | -9.294E-03 | 2.627E-02 | 3.476E-02 | 0 | 0 | 0 | 0 |
| 7 | 0 | -1.454E-02 | 4.235E-02 | 2.168E-02 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.185E-01 | -4.313E-02 | 3.789E-02 | -2.964E-02 | 2.574E-02 | 7.214E-02 | -4.822E-02 |
| 9 | 4.243 | -2.503E-02 | -6.12E-02 | 2.366E-02 | 4.859E-02 | 2.543E-03 | -1.847E-03 | 0 |
| 10 | -3.919 | -5.027E-02 | -1.626E-02 | 1.052E-01 | -4.351E-02 | -4.569E-03 | 2.486E-03 | -3.554E-04 |
| 11 | -0.7832 | 1.336E-01 | -4.001E-02 | 2.059E-02 | 8.561E-03 | -3.125E-03 | -2.519E-03 | 7.539E-04 |
| 12 | -20.14 | -1.277E-01 | 6.972E-02 | -4.182E-02 | 2.102E-02 | -5.891E-03 | 8.238E-04 | -4.561E-05 |
| 13 | -8.448 | -5.264E-02 | 2.013E-02 | -7.766E-03 | 2.154E-03 | -3.836E-04 | 3.835E-05 | -1.599E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.28 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.0 deg | 3.06 | mm | 0.0612 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
