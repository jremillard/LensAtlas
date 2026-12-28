# Wide-angle lens, 5 elements, 2.74 mm, f/2.2

- lens: US10627604B2/example-4
- source: US10627604B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 6
aspheric surfaces. The focal length is 2.74 mm at f/2.2, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.003 | 0.4 | 1.5348 / 55.7 | element 1, conic |
| 2 | 2.464 | 0.733 | air | conic |
| 3 | 4.13 | 0.4 | 1.5348 / 55.7 | element 2, conic |
| 4 | 3.705 | 1.021 | air | conic |
| 5 | -4.371 | 2.562 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -2.636 | 0.385 | air | asphere |
| 7 | infinity | 1.079 | air | stop |
| 8 | 3.772 | 1.824 | 1.5348 / 55.7 | element 4, asphere |
| 9 | -1.884 | 0.1 | air | asphere |
| 10 | -2.26 | 0.412 | 1.6503 / 21.5 | element 5, asphere |
| 11 | -21.015 | 0.577 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 3.216 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -193.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.008206 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.9229 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2.396 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 2.817E-03 | -1.168E-03 | 2.058E-04 | 1.088E-05 | 0 | 0 | 0 |
| 6 | 0.519 | 1.622E-02 | 1.984E-03 | -8.682E-04 | 2.419E-04 | 0 | 0 | 0 |
| 8 | 0 | 1.473E-02 | 5.57E-03 | -6.132E-03 | 1.962E-03 | -1.612E-04 | -6.517E-05 | 1.108E-05 |
| 9 | -6.277 | -8.161E-02 | 6.457E-02 | -3.374E-02 | 1.074E-02 | -1.903E-03 | 1.482E-04 | -1.648E-06 |
| 10 | 0 | -2.667E-02 | 3.996E-02 | -1.035E-02 | -8.131E-04 | 1.492E-03 | -3.762E-04 | 3.227E-05 |
| 11 | 0 | -2.789E-02 | 3.1E-02 | -7.884E-03 | 1.146E-03 | 1.948E-05 | 3.02E-05 | -8.23E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.011 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
