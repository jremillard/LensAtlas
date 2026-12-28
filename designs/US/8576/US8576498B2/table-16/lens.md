# Miniature camera lens, 5 elements, 3.26 mm, f/2.7

- lens: US8576498B2/table-16
- source: US8576498B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.26
- f_number: 2.7
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.26 mm at f/2.7, with a half field of
35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.722397 | 0.475 | 1.53 / 55.8 | element 1, asphere |
| 2 | -17.564458 | 0.179 | air | asphere |
| 3 | infinity | -0.025 | air | stop |
| 4 | 2.039145 | 0.35 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.361101 | 0.248 | air | asphere |
| 6 | 9.118799 | 0.664 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.270115 | 0.459 | air | asphere |
| 8 | -0.841349 | 0.595 | 1.607 / 26.6 | element 4, asphere |
| 9 | -1.791941 | 0.07 | air | asphere |
| 10 | 1.409477 | 0.884 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.312832 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.02221 | 4.25961E-02 | 2.03079E-02 | 1.95642E-02 | -2.17286E-02 | 2.36549E-02 | 0 | 0 |
| 2 | -20 | 9.38867E-02 | 8.41057E-02 | -1.77362E-01 | 2.89712E-01 | -1.39804E-01 | 0 | 0 |
| 4 | 1.81589 | -1.81055E-01 | 1.03442E-01 | -5.01006E-01 | 1.29555E+00 | -2.12119E+00 | 0 | 0 |
| 5 | -1.27614 | -2.06402E-01 | 1.84377E-01 | -3.88595E-01 | 6.12348E-01 | -5.12463E-01 | 0 | 0 |
| 6 | 20 | -7.5719E-02 | -1.2091E-01 | 3.23539E-01 | -8.06574E-01 | 5.46858E-01 | 0 | 0 |
| 7 | -3.94719 | -1.84232E-01 | -1.24669E-01 | 1.65269E-01 | -3.70162E-02 | -1.64329E-01 | 0 | 0 |
| 8 | -5.00628 | -1.21106E-01 | 9.7762E-03 | 1.06136E-01 | -3.17441E-02 | -3.05174E-02 | -3.08256E-03 | 0 |
| 9 | -3.39387 | -1.75358E-04 | -3.78529E-02 | 7.96447E-02 | -4.12473E-02 | 1.30703E-02 | -2.406E-03 | 0 |
| 10 | -9.28897 | -1.54067E-01 | 1.44772E-02 | 2.23371E-02 | -1.56705E-02 | 1.09028E-03 | 2.4255E-03 | -5.78299E-04 |
| 11 | -5.66396 | -7.13963E-02 | 2.19512E-02 | -5.12878E-03 | 1.92539E-04 | 5.05435E-05 | 2.59295E-06 | -1.48388E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.26 | mm | 0.013 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.84 | mm | 0.0467 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.08 | mm | 0.0646 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.37 | mm | 0.131 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
