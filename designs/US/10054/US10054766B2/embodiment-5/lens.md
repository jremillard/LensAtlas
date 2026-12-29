# Miniature camera lens, 6 elements, 3.926 mm

- lens: US10054766B2/embodiment-5
- source: US10054766B2
- example: Numerical Embodiment 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.926
- f_number: not given
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens system
and photographing apparatus having the same". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.926 mm, with a half field of 39.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.579 | 0.32 | 1.544 / 56 | element 1, asphere |
| 2 | 1.763 | 0.1 | air | asphere |
| 3 | 1.446 | 0.804 | 1.544 / 56 | element 2, asphere |
| 4 | -7.248 | 0.033 | air | asphere |
| 5 | -29.623 | 0.26 | 1.65 / 21.5 | element 3, asphere |
| 6 | 4.757 | 0.307 | air | asphere |
| 7 | -20.218 | 0.443 | 1.65 / 21.5 | element 4, asphere |
| 8 | -25.215 | 0.371 | air | asphere |
| 9 | 20.893 | 0.695 | 1.535 / 56 | element 5, asphere |
| 10 | 4.538 | 0.03 | air | asphere |
| 11 | 1.606 | 1.019 | 1.535 / 56 | element 6, asphere |
| 12 | 1.806 | 0.381 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.1 |  |
| 14 | infinity | 0.467 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.31563 | -2.089E-02 | 1.547E-02 | -5.812E-02 | 1.1772E-01 | -1.222E-01 |
| 2 | -1.45082 | -7.989E-02 | 5.09E-02 | -8.755E-02 | 2.5641E-01 | -3.3757E-01 |
| 3 | -0.23638 | -8.06E-02 | 4.899E-02 | -1.5154E-01 | 4.1036E-01 | -5.594E-01 |
| 4 | 0 | -1.2561E-01 | 4.041E-01 | -8.9832E-01 | 1.26061E+00 | -1.13276E+00 |
| 5 | 98.90508 | -1.2241E-01 | 4.9016E-01 | -1.03004E+00 | 1.43688E+00 | -1.33699E+00 |
| 6 | -53.34272 | 3.605E-02 | 9.117E-02 | -9.409E-02 | 1.524E-02 | 6.115E-02 |
| 7 | 0 | -5.975E-02 | 1.4E-03 | 1.2512E-01 | -1.7627E-01 | 1.2275E-01 |
| 8 | 0 | -4.025E-02 | -3.872E-02 | 1.1299E-01 | -1.0853E-01 | 7.053E-02 |
| 9 | 0 | 8.709E-02 | -1.2183E-01 | 5.048E-02 | 1.179E-02 | -2.596E-02 |
| 10 | 0 | 4.94E-02 | -2.902E-02 | 3E-03 | 2.04E-03 | -9.8E-04 |
| 11 | -3.03278 | -1.1638E-01 | 6.232E-02 | -2.684E-02 | 7.24E-03 | -1.1E-03 |
| 12 | -3.05317 | -6.597E-02 | 2.369E-02 | -7.57E-03 | 1.57E-03 | -2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.926 | mm | 0.0157 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, distance
  to the image, aspheric terms.
- No F-number is printed and the table marks no stop.
