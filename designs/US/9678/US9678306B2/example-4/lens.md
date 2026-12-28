# Miniature camera lens, 5 elements, 2.92 mm, f/2.4

- lens: US9678306B2/example-4
- source: US9678306B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: 2.4
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 2.92 mm at f/2.4, with a
half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.091 | air | stop |
| 2 | 1.638 | 0.349 | 1.544 / 55.57 | element 1, asphere |
| 3 | 3.535 | 0.092 | air | asphere |
| 4 | 2.546 | 0.345 | 1.544 / 55.57 | element 2, asphere |
| 5 | -19.086 | 0.061 | air | asphere |
| 6 | -3.423 | 0.246 | 1.614 / 25.58 | element 3, asphere |
| 7 | 8.564 | 0.219 | air | asphere |
| 8 | infinity | 0.263 | 1.544 / 55.57 | asphere |
| 9 | infinity | 0.1 | air | asphere |
| 10 | -11.981 | 0.409 | 1.544 / 55.57 | element 4, asphere |
| 11 | -0.97 | 0.234 | air | asphere |
| 12 | 15.3667 | 0.427 | 1.535 / 56.16 | element 5, asphere |
| 13 | 0.9209 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.543 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -13.07 | 3.185E-01 | -8.798E-01 | 1.714E+00 | -2.691E+00 | 9.089E-01 | -1.764E-01 |
| 3 | 0 | -2.337E-01 | -2.887E-01 | -1.081E+00 | 3.861E+00 | -8.083E+00 | 6.222E+00 |
| 4 | 0 | -1.468E-01 | -4.634E-01 | 1.231E+00 | -9.378E+00 | 1.967E+01 | -1.542E+01 |
| 5 | 0 | -1.743E-01 | 1.148E-02 | 5.754E-01 | -4.484E+00 | 6.212E+00 | -2.875E+00 |
| 6 | -4.078 | -3.297E-01 | 9.842E-02 | 1.953E+00 | -4.711E+00 | 3.458E+00 | 0 |
| 7 | 96.77 | -1.302E-01 | -9.001E-02 | 6.292E-01 | -7.27E-01 | 2.629E-01 | 0 |
| 8 | 0 | -1.155E-01 | 1.429E-01 | -1.123E+00 | 2.621E+00 | -2.59E+00 | 9.429E-01 |
| 9 | 0 | -2.681E-01 | 5.027E-02 | -3.726E-03 | 7.303E-02 | 0 | 0 |
| 10 | -350.6 | -6.971E-02 | -7.057E-03 | 2.317E-02 | -1.584E-02 | 0 | 0 |
| 11 | -5.607 | -1.505E-01 | 5.047E-01 | -7.642E-01 | 6.239E-01 | -2.254E-01 | 2.247E-02 |
| 12 | 0 | -2.152E-01 | -3.259E-02 | 4.832E-02 | 2.043E-03 | 6.402E-03 | -4.864E-03 |
| 13 | -4.981 | -1.917E-01 | 1.162E-01 | -5.59E-02 | 1.654E-02 | -2.586E-03 | 1.5E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.98 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
