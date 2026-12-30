# Miniature camera lens, 5 elements, 3.758 mm, f/2.54

- lens: US8467137B2/example-3
- source: US8467137B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.758
- f_number: 2.54
- half_field_deg: 37.32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens unit". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.758 mm at f/2.54, with a half field of 37.32
degrees.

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
- Half field: 37.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.694 | 0.605 | 1.535 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | -5.188 | 0.025 | air | 2 in the patent, asphere |
| 4 | 11.629 | 0.29 | 1.614 / 25.6 | 3 in the patent, element 2, asphere |
| 5 | 1.857 | 0.38 | air | 4 in the patent, asphere |
| 6 | 8.068 | 0.49 | 1.535 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 7.62 | 0.28 | air | 6 in the patent, asphere |
| 8 | -7.166 | 0.7 | 1.535 / 56.2 | 7 in the patent, element 4, asphere |
| 9 | -0.908 | 0.17 | air | 8 in the patent, asphere |
| 10 | -6.939 | 0.49 | 1.535 / 56.2 | 9 in the patent, element 5, asphere |
| 11 | 1.049 | 0.43 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 | 11 in the patent |
| 13 | infinity | 0.501 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.549 | 2.383E-02 | 4.477E-03 | -6.883E-02 | 0 | 0 | 0 |
| 3 | 0 | 1.06E-01 | -2.933E-01 | 1.094E-01 | 0 | 0 | 0 |
| 4 | 0 | 4.334E-02 | -8.738E-02 | -1.232E-01 | 1.59E-01 | 0 | 0 |
| 5 | -0.5326 | -7.034E-02 | 2.554E-01 | -3.344E-01 | 2.352E-01 | -5.973E-02 | 0 |
| 6 | -18.75 | -1.148E-01 | -3.624E-03 | 1.284E-01 | -8.943E-02 | 2.052E-02 | 0 |
| 7 | 0 | -7.732E-02 | -1.08E-01 | 1.003E-01 | -5.631E-02 | 1.15E-02 | 0 |
| 8 | 0 | 3.435E-02 | -7.87E-02 | -7.35E-02 | 8.048E-02 | -3.213E-02 | 0 |
| 9 | -4.072 | -1.299E-01 | 1.6E-01 | -1.711E-01 | 8.84E-02 | -1.531E-02 | 0 |
| 10 | 0 | -1.504E-01 | 5.571E-02 | -5.591E-03 | 0 | 0 | 0 |
| 11 | -7.576 | -1.208E-01 | 6.192E-02 | -2.288E-02 | 4.966E-03 | -5.853E-04 | 2.871E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7579 | mm | 0.015 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces.
