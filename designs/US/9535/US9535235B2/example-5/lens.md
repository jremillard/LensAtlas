# Miniature camera lens, 5 elements, 3.04 mm, f/2

- lens: US9535235B2/example-5
- source: US9535235B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 3.04 mm at f/2, with a
half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.221 | air | stop |
| 2 | 1.295 | 0.478 | 1.544 / 55.57 | element 1, asphere |
| 3 | -90 | 0.042 | air | asphere |
| 4 | 5.23 | 0.185 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.78 | 0.324 | air | asphere |
| 6 | infinity | 0.434 | 1.535 / 56.16 | asphere |
| 7 | infinity | 0.257 | air | asphere |
| 8 | -3.94 | 0.401 | 1.544 / 55.57 | element 3, asphere |
| 9 | -0.746 | 0.015 | air | asphere |
| 10 | 2.581 | 0.271 | 1.535 / 56.16 | element 4, asphere |
| 11 | 0.812 | 0.323 | air | asphere |
| 12 | -2.1793 | 0.202 | 1.535 / 56.16 | element 5, asphere |
| 13 | -90 | 0.1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.491 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.4 | -9.533E-02 | 7.999E-02 | -9.243E-01 | 1.047E+00 | 1.092E+00 | -3.108E+00 |
| 3 | 0 | -3.619E-01 | 2.175E+00 | -7.599E+00 | 1.77E+01 | -2.515E+01 | 1.452E+01 |
| 4 | 0 | -6.459E-01 | 3.721E+00 | -1.167E+01 | 2.44E+01 | -3.311E+01 | 1.974E+01 |
| 5 | -10.3 | -1.236E-01 | 1.676E+00 | -3.984E+00 | 6.095E+00 | -7.168E+00 | 4.51E+00 |
| 6 | 0 | -2.495E-01 | 2.804E-01 | -3.658E-01 | 9.93E-01 | -7.65E-01 | 0 |
| 7 | 0 | -2.601E-01 | 1.442E-01 | -2.674E-01 | 2.402E-01 | 0 | 0 |
| 8 | 0 | 4.933E-02 | -1.711E-01 | 2.357E-03 | 8.243E-02 | -5.936E-02 | 0 |
| 9 | -5.504 | -2.025E-01 | 2.405E-01 | -1.74E-01 | 1.34E-01 | -5.416E-02 | 3.884E-03 |
| 10 | 0 | -4.168E-01 | 1.262E-01 | 1.634E-02 | -1.045E-02 | 2.257E-03 | -9.585E-04 |
| 11 | -8.862 | -2.11E-01 | 1.105E-01 | -4.262E-02 | 1.179E-02 | -2.696E-03 | 3.113E-04 |
| 12 | 0 | 9.999E-02 | -1.622E-02 | -1.281E-04 | 4.22E-04 | 0 | 0 |
| 13 | 0 | -3.193E-02 | 2.491E-03 | 1.423E-03 | -3.129E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.73 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
