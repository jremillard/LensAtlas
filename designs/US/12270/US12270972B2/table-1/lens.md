# Miniature camera lens, 6 elements, 3.388 mm, f/2.25

- lens: US12270972B2/table-1
- source: US12270972B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.388
- f_number: 2.25
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI LIANYI OPTICS CO., LTD. from the patent "Optical lens, camera
module and terminal". It has 6 elements and 12 aspheric surfaces. The focal length is 3.388 mm at
f/2.25, with a half field of 43.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 2.25 (focal length divided by entrance pupil diameter).
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4530945 | 0.497089 | 1.5445 / 55.987 | element 1, asphere |
| 2 | 5.5331834 | 0.086 | air | asphere |
| 3 | 7.05508748 | 0.193257 | 1.6613 / 20.373 | element 2, asphere |
| 4 | 3.1336421 | 0.165401 | air | asphere |
| 5 | 5.9242211 | 0.360717 | 1.5445 / 55.987 | element 3, asphere |
| 6 | -10.079224 | 0.151247 | air | asphere |
| 7 | -1.9139194 | 0.246014 | 1.6397 / 23.529 | element 4, asphere |
| 8 | -3.5736153 | 0.212066 | air | asphere |
| 9 | 7.28402932 | 0.558549 | 1.5445 / 55.987 | element 5, asphere |
| 10 | -1.3188902 | 0.126124 | air | asphere |
| 11 | -5.1488168 | 0.59952 | 1.5348 / 23.529 | element 6, asphere |
| 12 | 1.3527925 | 0.399996 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.167 | filter or cover glass |
| 14 | infinity | 0.530699 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.2129 | -2.81E-02 | 1.894E-01 | -8.996E-01 | 2.7908E+00 | -5.3196E+00 | 5.3533E+00 | -2.1578E+00 | -1.937E-01 | 3.43E-02 |
| 2 | 29.2881 | -9.26E-02 | 5.75E-02 | 2.737E-01 | -2.0198E+00 | 5.0333E+00 | -9.4528E+00 | 7.645E+00 | -1.2765E+00 | 2.712E-01 |
| 3 | 68.7498 | -1.803E-01 | 3.564E-01 | -3.839E-01 | -7.164E-01 | 2.0814E+00 | -4.2337E+00 | 1.0801E+00 | 2.4804E+00 | 4.399E-01 |
| 4 | 12.0931 | -1.78E-01 | 6.76E-02 | 1.8171E+00 | -8.4692E+00 | 1.64629E+01 | -1.66478E+01 | 6.1387E+00 | 9.947E-01 | -5.149E-01 |
| 5 | -90.2631 | -7.87E-02 | -7.02E-02 | -6.834E-01 | 5.3472E+00 | -2.28262E+01 | 5.23354E+01 | -6.22405E+01 | 3.01466E+01 | -6.454E-01 |
| 6 | 83.5022 | -7.92E-02 | 1.894E-01 | -1.7734E+00 | 5.4149E+00 | -1.02017E+01 | 1.1915E+01 | -8.7172E+00 | 3.6403E+00 | -3.455E-01 |
| 7 | 0.7175 | -3.77E-02 | 8.99E-02 | 1.3E-02 | -3.26E-02 | -6.59E-02 | -1E-03 | 8.39E-02 | 1.008E-01 | -1.239E-01 |
| 8 | 7.3481 | -8.92E-02 | 1.045E-01 | -2.277E-01 | 4.978E-01 | -3.371E-01 | 2.75E-02 | 3.69E-02 | -7.9E-03 | 1.6E-03 |
| 9 | -51.7614 | 1.92E-02 | 8.15E-02 | 5E-03 | -6.838E-01 | 1.2117E+00 | -1.0743E+00 | 5.271E-01 | -1.369E-01 | 1.54E-02 |
| 10 | -10.524 | -1.476E-01 | 8.015E-01 | -1.2816E+00 | 1.1344E+00 | -6.744E-01 | 2.569E-01 | -5.39E-02 | 4.6E-03 | 2.05E-05 |
| 11 | -0.7987 | -9.65E-02 | 3.3E-02 | -1.3E-03 | 9E-04 | -8E-04 | 2E-04 | -1.4E-05 | -6.7E-08 | 4.16E-08 |
| 12 | -8.429 | -1.018E-01 | 4.32E-02 | -1.98E-02 | 8.2E-03 | -2.1E-03 | 3E-04 | -1.6E-05 | -5.3E-08 | 2.7E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.388 | mm | 0.0136 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
