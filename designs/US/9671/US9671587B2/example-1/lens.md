# Miniature camera lens, 4 elements, 4.12 mm, f/1.9

- lens: US9671587B2/example-1
- source: US9671587B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.12
- f_number: 1.9
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of five optical
elements". It has 4 elements and 10 aspheric surfaces. The focal length is 4.12 mm at f/1.9, with a
half field of 35.2 degrees.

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
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.402 | air | stop |
| 2 | 1.644 | 0.748 | 1.544 / 55.57 | element 1, asphere |
| 3 | 90 | 0.052 | air | asphere |
| 4 | 11.613 | 0.215 | 1.635 / 23.91 | element 2, asphere |
| 5 | 2.517 | 0.466 | air | asphere |
| 6 | infinity | 0.633 | 1.535 / 56.16 | asphere |
| 7 | infinity | 0.323 | air | asphere |
| 8 | -8.155 | 0.503 | 1.544 / 55.57 | element 3, asphere |
| 9 | -1.308 | 0.476 | air | asphere |
| 10 | -6.842 | 0.397 | 1.535 / 56.16 | element 4, asphere |
| 11 | 1.697 | 0.23 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.727 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.4117 | -3.212E-03 | -6.023E-03 | -1.309E-02 | 2.252E-03 | 1.951E-02 | -1.568E-02 |
| 3 | 0 | -1.135E-01 | 3.552E-01 | -6.586E-01 | 8.274E-01 | -6.098E-01 | 1.774E-01 |
| 4 | 0 | -2.139E-01 | 6.165E-01 | -9.869E-01 | 1.112E+00 | -7.857E-01 | 2.355E-01 |
| 5 | -2.373 | -9.186E-02 | 3.325E-01 | -3.704E-01 | 3.025E-01 | -1.589E-01 | 5.025E-02 |
| 6 | 0 | -1.293E-01 | 2.269E-02 | -6.079E-02 | 5.781E-02 | -2.733E-02 | 0 |
| 7 | 0 | -9.599E-02 | -2.196E-02 | -1.083E-02 | 5.841E-03 | 0 | 0 |
| 8 | 0 | 9.295E-03 | -1.398E-02 | -2.102E-02 | 8.422E-03 | -6.68E-05 | 0 |
| 9 | -4.298 | -5.197E-02 | 5.262E-02 | -2.682E-02 | 6.45E-03 | -3.728E-04 | 0 |
| 10 | 0 | -8.398E-02 | 1.24E-02 | 3.929E-03 | -9.315E-04 | 4.98E-05 | 0 |
| 11 | -8.721 | -7.147E-02 | 2.276E-02 | -6.033E-03 | 9.777E-04 | -8.205E-05 | 2.803E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.12 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.2 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
