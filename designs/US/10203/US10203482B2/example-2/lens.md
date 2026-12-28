# Miniature camera lens, 6 elements, 4.27 mm, f/2.21

- lens: US10203482B2/example-2
- source: US10203482B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.21
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.27 mm at f/2.21, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.297 | air | stop |
| 2 | 1.629 | 0.6 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 6.334 | 0.071 | air | asphere |
| 4 | 6.327 | 0.241 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 3.137 | 0.283 | air | asphere |
| 6 | 6.186 | 0.457 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 25.405 | 0.381 | air | asphere |
| 8 | -6.854 | 0.356 | 1.6391 / 23.25 | element 4, asphere |
| 9 | -22.061 | 0.182 | air | asphere |
| 10 | 10.585 | 0.558 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.537 | 0.087 | air | asphere |
| 12 | -11.818 | 0.588 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 1.222 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.657 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.815E-03 | 2.576E-02 | -8.765E-02 | 1.083E-01 | -5.921E-02 | 0 | 0 |
| 3 | 0 | -2.319E-01 | 4.416E-01 | -4.096E-01 | 1.188E-01 | 0 | 0 | 0 |
| 4 | 0 | -3.345E-01 | 7.644E-01 | -7.303E-01 | 2.759E-01 | -1.226E-02 | 0 | 0 |
| 5 | 0 | -2.022E-01 | 5.221E-01 | -5.23E-01 | 2.994E-01 | -6.143E-02 | 0 | 0 |
| 6 | 0 | -1.591E-01 | 1.377E-01 | -1.759E-01 | 1.874E-01 | -5.946E-02 | 0 | 0 |
| 7 | 0 | -8.082E-02 | -3.405E-02 | 6.154E-02 | -4.191E-02 | 2.316E-02 | 0 | 0 |
| 8 | 0 | -6.385E-02 | 1.468E-02 | -9.821E-03 | -1.241E-02 | 2.115E-02 | -8.496E-03 | 0 |
| 9 | 0 | -1.386E-01 | 1.447E-01 | -1.928E-01 | 1.788E-01 | -9.057E-02 | 2.335E-02 | -2.443E-03 |
| 10 | 0 | 2.334E-03 | -1.531E-02 | -9.872E-03 | 2.639E-03 | 0 | 0 | 0 |
| 11 | -9.875 | 7.014E-02 | -1.45E-02 | -6.908E-03 | -2.369E-03 | 3.256E-03 | -8.499E-04 | 6.955E-05 |
| 12 | 0 | -1.041E-01 | 2.231E-02 | 1.032E-02 | -5.034E-03 | 7.695E-04 | -4.072E-05 | -4.526E-08 |
| 13 | -7.946 | -8.367E-02 | 3.971E-02 | -1.508E-02 | 3.748E-03 | -5.7E-04 | 4.715E-05 | -1.601E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
