# Miniature camera lens, 5 elements, 5.4 mm, f/2.09

- lens: US10809494B2/example-2
- source: US10809494B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.09
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 5.4 mm at f/2.09, with a half field of 22.8 degrees.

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
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.75 | air | stop |
| 2 | 1.4429 | 1.0227 | 1.544 / 55.86 | element 1, asphere |
| 3 | -70.9771 | 0.2606 | air | asphere |
| 4 | -4.4484 | 0.2329 | 1.661 / 20.37 | element 2, asphere |
| 5 | 5.0441 | 0.2447 | air | asphere |
| 6 | 13.4574 | 0.3876 | 1.661 / 20.37 | element 3, asphere |
| 7 | 54.8964 | 0.8788 | air | asphere |
| 8 | -3.2251 | 0.2941 | 1.544 / 55.86 | element 4, asphere |
| 9 | -15.0431 | 0.0727 | air | asphere |
| 10 | -55.7918 | 0.9964 | 1.661 / 20.37 | element 5, asphere |
| 11 | -50 | 0.1 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.5604 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.212629E-03 | 1.399415E-03 | 3.036777E-04 | -9.964776E-04 | 3.116416E-04 | 0 | 0 |
| 3 | 0 | 6.519639E-02 | -1.922983E-02 | -1.23431E-02 | 1.503697E-02 | -3.859927E-03 | 0 | 0 |
| 4 | 0 | 2.437222E-01 | -3.129261E-01 | 3.341045E-01 | -2.904179E-01 | 2.83657E-01 | -1.924156E-01 | 5.617813E-02 |
| 5 | 0 | 1.968097E-01 | -8.486969E-01 | 4.7479E+00 | -1.773828E+01 | 3.832227E+01 | -4.298765E+01 | 1.97982E+01 |
| 6 | 0 | -1.262989E-01 | -5.100122E-01 | 3.36274E+00 | -1.197436E+01 | 2.379143E+01 | -2.445516E+01 | 1.03541E+01 |
| 7 | 0 | -6.531912E-02 | -1.021886E-02 | 4.883367E-01 | -1.78147E+00 | 3.49261E+00 | -3.15E+00 | 1.189007E+00 |
| 8 | 0 | 2.073036E-03 | -1.614293E-01 | 1.810588E-01 | -9.21383E-02 | 2.349837E-02 | -2.637752E-03 | 2.764803E-04 |
| 9 | 0 | 9.767431E-02 | -2.019847E-01 | 1.22248E-01 | -3.774958E-02 | 5.862099E-03 | -6.619518E-04 | 4.743618E-05 |
| 10 | 0 | 2.676764E-02 | -3.597268E-02 | -2.167341E-02 | 3.024803E-02 | -1.238345E-02 | 2.137989E-03 | -1.326379E-04 |
| 11 | 0 | -5.106757E-02 | 1.613648E-02 | -3.388748E-03 | -2.054324E-03 | 1.286919E-03 | -2.617532E-04 | 1.855499E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.8 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
