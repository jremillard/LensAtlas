# Miniature camera lens, 5 elements, 3.28 mm

- lens: US10915997B2/example-4
- source: US10915997B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging device and imaging lens". It
has 5 elements and 9 aspheric surfaces. The focal length is 3.28 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.149 | air | stop in the patent, stop |
| 2 | 1.767 | 0.6 | 1.535 / 56.3 | 1 in the patent, element 1, asphere |
| 3 | -4.496 | 0.03 | air | 2 in the patent |
| 4 | 5.438 | 0.34 | 1.635 / 23.9 | 3 in the patent, element 2, asphere |
| 5 | 1.531 | 0.41 | air | 4 in the patent, asphere |
| 6 | 4.666 | 0.57 | 1.535 / 56.3 | 5 in the patent, element 3, asphere |
| 7 | -17.848 | 0.35 | air | 6 in the patent, asphere |
| 8 | -0.756 | 0.34 | 1.55 / 36 | 7 in the patent, element 4, asphere |
| 9 | -0.871 | 0.02 | air | 8 in the patent, asphere |
| 10 | 1.22 | 0.6 | 1.535 / 56.3 | 9 in the patent, element 5, asphere |
| 11 | 1.025 | 0.571 | air | 10 in the patent, asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 | 11 in the patent |
| 13 | infinity | 0.39 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 9.7185E-02 | 0 | -2.2726E-01 | 0 | 1.2045E-01 | 0 |
| 4 | 0 | 1.3188E-03 | 3.3205E-02 | -5.796E-02 | 6.2657E-02 | 3.0872E-02 | -2.2743E-01 | 3.9191E-02 |
| 5 | 0 | 2.9364E-02 | 1.0836E-01 | 8.5403E-02 | -1.5079E-01 | 6.9473E-02 | 2.6619E-03 | 3.7786E-02 |
| 6 | 0 | -5.5912E-02 | 9.5525E-02 | -2.7083E-01 | 1.4807E-01 | 1.0084E-01 | -6.348E-02 | -1.144E-01 |
| 7 | 8.81 | -9.9884E-03 | -1.5103E-01 | 2.2389E-01 | -7.3877E-02 | -1.6079E-01 | 2.5632E-02 | 1.0761E-01 |
| 8 | -0.702 | 1.3623E-01 | 8.708E-02 | -1.5454E-01 | 3.0729E-01 | 1.1437E-01 | -5.8115E-02 | -7.7784E-02 |
| 9 | -4.063 | -2.8664E-01 | -9.4381E-02 | 2.0211E-01 | 9.7003E-02 | -5.5577E-03 | -2.386E-02 | 1.1787E-03 |
| 10 | -0.654 | -3.5589E-01 | 6.0149E-02 | 7.5188E-03 | 8.1378E-04 | -1.792E-02 | -4.1868E-03 | 2.4939E-03 |
| 11 | -5.859 | -3.5564E-03 | -1.1528E-01 | 9.7644E-02 | -3.5722E-02 | 5.4397E-03 | -3.7654E-03 | 1.0686E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -5.8501E-02 | 0 | 1.2268E-02 | 0 | 0 | 0 | 0 |
| 4 | 2.4208E-01 | -7.7446E-02 | -2.4241E-02 | 0 | 0 | 0 | 0 |
| 5 | -2.3348E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 8.7038E-03 | 5.2417E-02 | 0 | 0 | 0 | 0 | 0 |
| 7 | 6.6789E-02 | -1.8704E-02 | -4.1219E-02 | -1.4758E-01 | 5.2541E-02 | 1.4754E-01 | -8.0404E-02 |
| 8 | -8.3167E-03 | 6.9774E-03 | 1.2104E-02 | 0 | 0 | 0 | 0 |
| 9 | -4.6523E-03 | -4.9519E-03 | -4.3538E-03 | 3.8825E-03 | 0 | 0 | 0 |
| 10 | 8.637E-04 | 8.8406E-04 | 1.7634E-05 | 6.6527E-06 | -1.1932E-04 | 0 | 0 |
| 11 | 1.4258E-04 | -1.4837E-04 | 1.0163E-04 | -1.9734E-05 | -3.9344E-06 | 1.5372E-06 | 2.43E-06 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 |
| 11 | -1.4365E-06 | -3.1072E-07 | -5.587E-10 | 8.0269E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
