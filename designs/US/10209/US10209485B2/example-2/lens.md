# Miniature camera lens, 4 elements, 2.49 mm, f/2.1

- lens: US10209485B2/example-2
- source: US10209485B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.49
- f_number: 2.1
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.49 mm at f/2.1, with a half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.113 | air | stop |
| 2 | 1.198 | 0.489 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 5.731 | 0.279 | air | asphere |
| 4 | -2.91 | 0.22 | 1.6503 / 21.54 | element 2, asphere |
| 5 | -7.565 | 0.14 | air | asphere |
| 6 | -1.977 | 0.569 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -0.693 | 0.03 | air | asphere |
| 8 | 1.977 | 0.44 | 1.5348 / 55.66 | element 4, asphere |
| 9 | 0.625 | 0.248 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.664 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.539E-02 | -4.73E-01 | 1.627E+00 | -3.099E+00 | 0 | 0 | 0 |
| 3 | 0 | -2.5E-01 | 9.864E-03 | -2.204E+00 | 2.885E+00 | -1.261E+00 | 0 | 0 |
| 4 | 0 | -6.829E-01 | -4.013E-01 | -3.979E+00 | 2.096E+01 | -2.001E+01 | 0 | 0 |
| 5 | -9.778 | 5.805E-02 | -2.37E+00 | 7.204E+00 | -1.272E+01 | 1.911E+01 | -1.214E+01 | 0 |
| 6 | 0 | 9.336E-01 | -2.34E+00 | 3.477E+00 | -2.589E+00 | 7.206E-01 | 0 | 0 |
| 7 | -4.649 | -3.942E-01 | 1.337E+00 | -2.342E+00 | 3.06E+00 | -2.473E+00 | 1.041E+00 | -1.758E-01 |
| 8 | 0 | -6.217E-01 | 5.986E-01 | -5.156E-01 | 3.681E-01 | -1.661E-01 | 3.987E-02 | -3.905E-03 |
| 9 | -5.14 | -2.72E-01 | 2.579E-01 | -1.953E-01 | 9.881E-02 | -3.148E-02 | 5.587E-03 | -4.136E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.49 | mm | 0.00996 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.41 | mm | 0.0593 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.92 | mm | 0.0154 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.0 deg | 2.29 | mm | 0.0458 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
