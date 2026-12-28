# Miniature camera lens, 6 elements, 3.408 mm, f/2.16

- lens: US9804364B2/example-16
- source: US9804364B2
- example: Example 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.408
- f_number: 2.16
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 3.408 mm at f/2.16, with a half field of 40.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.84 | 0.301 | 1.5348 / 55.66 | element 1, asphere |
| 2 | -39.848 | 0.025 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | 2.811 | 0.643 | 1.5348 / 55.66 | element 2, asphere |
| 5 | -5.467 | 0.231 | air | asphere |
| 6 | -3.109 | 0.22 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 90.98 | 0.261 | air | asphere |
| 8 | 17.13 | 0.457 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -5.316 | 0.187 | air | asphere |
| 10 | -1.937 | 0.496 | 1.6375 / 23.25 | element 5, asphere |
| 11 | -1.16 | 0.045 | air | asphere |
| 12 | 5.287 | 0.76 | 1.6142 / 25.58 | element 6, asphere |
| 13 | 1.075 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.547 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.323E-02 | 8.517E-03 | -4.25E-02 | 5.241E-02 | -1.307E-02 | -2.711E-03 | 0 |
| 2 | 0 | -4.24E-02 | -3.908E-02 | 4.395E-02 | 0 | 0 | 0 | 0 |
| 4 | 0 | 3.821E-02 | -1.414E-02 | -3.106E-02 | 0 | 0 | 0 | 0 |
| 5 | -47.27 | -1.539E-01 | -2.792E-02 | 1.476E-01 | -1.605E-01 | 3.622E-02 | 1.528E-02 | -5.24E-04 |
| 6 | 2.264 | -2.714E-01 | 3.104E-01 | 7.64E-02 | -2E-01 | 4.064E-02 | 2.39E-02 | 3.27E-03 |
| 7 | 0 | -1.969E-01 | 2.818E-01 | 1.678E-02 | -2.039E-01 | 1.511E-01 | -3.691E-02 | -9.3E-04 |
| 8 | 0 | -4.891E-02 | -1.083E-01 | 1.571E-01 | -1.735E-01 | 5.325E-02 | 2.623E-02 | -1.404E-02 |
| 9 | 7.694 | -3.174E-02 | 5.541E-03 | -1.941E-02 | -2.416E-03 | -6.383E-03 | 4.417E-03 | -1.796E-03 |
| 10 | 1.151 | 7.054E-02 | -4.921E-02 | 2.925E-02 | -7.971E-03 | -7.906E-03 | 5.456E-03 | -6.134E-04 |
| 11 | -0.4662 | 1.617E-01 | -1.48E-01 | 1.106E-01 | -5.4E-02 | 1.552E-02 | -8.732E-04 | 2.266E-04 |
| 12 | -6.929 | -2.034E-01 | 3.476E-02 | -1.497E-02 | 1.146E-02 | -3.971E-03 | 4.677E-04 | 5.244E-05 |
| 13 | -5.139 | -8.601E-02 | 3.514E-02 | -1.246E-02 | 3.096E-03 | -5.23E-04 | 5.2E-05 | -2.269E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.408 | mm | 0.0136 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.1 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
