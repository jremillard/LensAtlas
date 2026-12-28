# Miniature camera lens, 5 elements, 2.95 mm, f/2.04

- lens: US9575288B2/example-5
- source: US9575288B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 2.04
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.95 mm at f/2.04, with a half field of 37.5 degrees.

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
| 1 | infinity | -0.198 | air | stop |
| 2 | 1.266 | 0.513 | 1.544 / 55.57 | element 1, asphere |
| 3 | -5.235 | 0.017 | air | asphere |
| 4 | 5.111 | 0.189 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.287 | 0.371 | air | asphere |
| 6 | 8.291 | 0.399 | 1.535 / 56.16 | element 3, asphere |
| 7 | 8.332 | 0.227 | air | asphere |
| 8 | -8.13 | 0.467 | 1.535 / 56.16 | element 4, asphere |
| 9 | -0.817 | 0.203 | air | asphere |
| 10 | -4.335 | 0.363 | 1.535 / 56.16 | element 5, asphere |
| 11 | 0.999 | 0.264 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.766 | 3.077E-01 | -3.604E-01 | 7.02E-01 | -6.805E-01 | 0 | 0 | 0 |
| 3 | 0 | 2.12E-01 | 9.292E-02 | -1.164E+00 | 7.97E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.247E-01 | 1.205E+00 | -3.654E+00 | 3.456E+00 | -8.493E-01 | 0 | 0 |
| 5 | -3.865 | -1.053E-01 | 1.152E+00 | -2.272E+00 | 1.855E+00 | -8.304E-02 | 0 | 0 |
| 6 | 0 | -2.276E-01 | 1.696E-02 | 2.506E-01 | -8.564E-02 | 3.639E-02 | 0 | 0 |
| 7 | 0 | -1.585E-01 | -2.513E-01 | 2.119E-01 | -2.105E-01 | 2.179E-01 | 0 | 0 |
| 8 | 0 | 1.2E-01 | -2.118E-01 | 1.093E-04 | -1.294E-01 | 1.124E-01 | 0 | 0 |
| 9 | -4.749 | -1.936E-01 | 5.604E-01 | -7.042E-01 | 4.667E-01 | -1.549E-01 | 2.334E-02 | -1.801E-03 |
| 10 | 0 | -2.104E-01 | 1.199E-01 | 2.532E-03 | -8.049E-03 | -2.687E-03 | 1.784E-03 | -2.29E-04 |
| 11 | -8.946 | -2.074E-01 | 1.533E-01 | -8.42E-02 | 2.721E-02 | -5.023E-03 | 4.796E-04 | -1.507E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.29 | mm | 0.0458 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
