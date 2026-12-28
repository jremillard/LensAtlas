# Miniature camera lens, 4 elements, 4.19 mm, f/2

- lens: US9671587B2/example-3
- source: US9671587B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.19
- f_number: 2
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of five optical
elements". It has 4 elements and 10 aspheric surfaces. The focal length is 4.19 mm at f/2, with a
half field of 34.7 degrees.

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
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.341 | air | stop |
| 2 | 1.585 | 0.669 | 1.544 / 55.57 | element 1, asphere |
| 3 | -31.39 | 0.024 | air | asphere |
| 4 | 5.71 | 0.206 | 1.635 / 23.91 | element 2, asphere |
| 5 | 1.861 | 0.576 | air | asphere |
| 6 | infinity | 0.488 | 1.535 / 56.16 | asphere |
| 7 | infinity | 0.371 | air | asphere |
| 8 | -4.732 | 0.454 | 1.544 / 55.57 | element 3, asphere |
| 9 | -1.338 | 0.446 | air | asphere |
| 10 | 90 | 0.488 | 1.535 / 56.16 | element 4, asphere |
| 11 | 1.502 | 0.23 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.743 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.2422 | 3.083E-03 | -6.044E-03 | -7.641E-03 | 1.146E-03 | 1.951E-02 | -1.568E-02 |
| 3 | 0 | -6.884E-02 | 3.406E-01 | -6.662E-01 | 8.367E-01 | -6.098E-01 | 1.774E-01 |
| 4 | 0 | -2.124E-01 | 6.075E-01 | -9.807E-01 | 1.115E+00 | -7.857E-01 | 2.355E-01 |
| 5 | -3.606 | -8.041E-02 | 3.326E-01 | -3.716E-01 | 3.174E-01 | -1.589E-01 | 5.025E-02 |
| 6 | 0 | -1.359E-01 | 3.874E-03 | -5.565E-02 | 4.841E-02 | -2.733E-02 | 0 |
| 7 | 0 | -9.388E-02 | -4.248E-02 | -7.408E-03 | 3.688E-03 | 0 | 0 |
| 8 | 0 | 6.244E-02 | -3.247E-02 | -2.286E-02 | 9.756E-03 | -1.882E-05 | 0 |
| 9 | -3.928 | -2.158E-02 | 4.277E-02 | -2.7E-02 | 7.239E-03 | -5.108E-04 | 0 |
| 10 | 0 | -1.297E-01 | 2.597E-02 | 1.856E-03 | -8.888E-04 | 6.383E-05 | 0 |
| 11 | -7.007 | -8.544E-02 | 2.733E-02 | -7.062E-03 | 1.044E-03 | -7.548E-05 | 1.848E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0168 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.11 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.7 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
