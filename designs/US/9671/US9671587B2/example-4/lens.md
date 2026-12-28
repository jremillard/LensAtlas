# Miniature camera lens, 4 elements, 4.11 mm, f/2

- lens: US9671587B2/example-4
- source: US9671587B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 2
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of five optical
elements". It has 4 elements and 10 aspheric surfaces. The focal length is 4.11 mm at f/2, with a
half field of 35.3 degrees.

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
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.321 | air | stop |
| 2 | 1.763 | 0.747 | 1.544 / 55.57 | element 1, asphere |
| 3 | -12.64 | 0.03 | air | asphere |
| 4 | 11.398 | 0.19 | 1.635 / 23.91 | element 2, asphere |
| 5 | 2.322 | 0.501 | air | asphere |
| 6 | infinity | 0.58 | 1.535 / 56.16 | asphere |
| 7 | infinity | 0.387 | air | asphere |
| 8 | 40.964 | 0.469 | 1.544 / 55.57 | element 3, asphere |
| 9 | -1.715 | 0.571 | air | asphere |
| 10 | -3.98 | 0.429 | 1.535 / 56.16 | element 4, asphere |
| 11 | 2.103 | 0.23 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.2124 | 2.005E-03 | -6.992E-03 | -9.355E-03 | -3.074E-03 | 1.951E-02 | -1.568E-02 |
| 3 | 0 | -7.788E-02 | 3.301E-01 | -6.853E-01 | 8.469E-01 | -6.098E-01 | 1.774E-01 |
| 4 | 0 | -2.16E-01 | 6.162E-01 | -9.979E-01 | 1.122E+00 | -7.857E-01 | 2.355E-01 |
| 5 | -4.827 | -1.088E-01 | 3.191E-01 | -3.254E-01 | 2.625E-01 | -1.589E-01 | 5.025E-02 |
| 6 | 0 | -1.526E-01 | 3.244E-02 | -7.239E-02 | 4.605E-02 | -2.733E-02 | 0 |
| 7 | 0 | -1.391E-01 | -1.487E-02 | -2.529E-03 | -1.321E-03 | 0 | 0 |
| 8 | 0 | 6.474E-03 | -4.307E-03 | -1.908E-02 | 7.613E-03 | -1.022E-03 | 0 |
| 9 | -5.45 | -7.912E-03 | 4.796E-02 | -2.867E-02 | 6.169E-03 | -3.491E-04 | 0 |
| 10 | 0 | -8.903E-02 | 1.602E-02 | 3.065E-03 | -5.86E-04 | 2.797E-06 | 0 |
| 11 | -8.828 | -7.811E-02 | 2.612E-02 | -6.599E-03 | 9.215E-04 | -6.064E-05 | 1.052E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.97 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.3 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
