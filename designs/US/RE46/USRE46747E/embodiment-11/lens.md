# Miniature camera lens, 5 elements, 2.2 mm, f/2.65

- lens: USRE46747E/embodiment-11
- source: USRE46747E
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2.65
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.2 mm at f/2.65, with a half field of
38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.88932 | 0.372 | 1.544 / 55.9 | element 1, asphere |
| 2 | 9.5637 | 0.015 | air | asphere |
| 3 | infinity | 0.064 | air | stop |
| 4 | 76.3838 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.47421 | 0.111 | air | asphere |
| 6 | 1.87298 | 0.232 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.48922 | 0.242 | air | asphere |
| 8 | -2.25845 | 0.283 | 1.65 / 21.4 | element 4, asphere |
| 9 | -4.8542 | 0.03 | air | asphere |
| 10 | 0.84625 | 0.469 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.68937 | 0.3 | air | asphere |
| 12 | infinity | 0.1 | 1.516 / 64.1 |  |
| 13 | infinity | 0.136 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.448548 | -5.85059E-02 | -1.42851E-01 | -1.21959E+00 | -1.23231E+00 | -2.54808E+00 | 6.59331E-01 | 0 |
| 2 | -894.672 | -4.26459E-01 | 5.02376E-01 | -2.34036E+00 | 3.86129E+00 | -4.24481E-01 | -1.61828E-01 | 0 |
| 4 | 0 | -3.11702E-01 | 2.58544E+00 | -1.27936E+00 | -6.54714E-01 | -4.21842E-01 | 2.70837E-01 | 0 |
| 5 | -7.9529 | -1.49839E-01 | 2.70971E+00 | -3.42914E-01 | 1.97696E+00 | -1.72993E-01 | 1.92078E-01 | 0 |
| 6 | -27.4951 | -3.80038E-01 | -2.10773E-01 | 3.40313E-01 | -3.19399E+00 | -3.03682E+00 | 5.86777E+00 | -3.70004E+00 |
| 7 | -21.0141 | -1.49837E-01 | -4.63623E-01 | 8.18347E-01 | -7.14987E-01 | -7.60853E-02 | -6.63676E-01 | 0 |
| 8 | -252.088 | 1.89162E-01 | -1.37577E+00 | 1.51214E+00 | -1.55392E+00 | 9.52445E-02 | 3.07718E-01 | 1.02469E+00 |
| 9 | -1.64555 | 2.50407E-01 | -6.1599E-01 | 7.90312E-02 | 3.76885E-01 | -9.78978E-02 | -3.09399E-01 | 1.92688E-01 |
| 10 | -16.4652 | -3.60422E-01 | 2.1673E-01 | -5.17629E-02 | 2.74577E-03 | 8.79829E-04 | -1.82048E-03 | 9.96584E-04 |
| 11 | -8.24454 | -1.78572E-01 | 8.25622E-02 | -4.49105E-02 | 9.02979E-03 | -2.94899E-03 | 1.03242E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.78 | mm | 0.0142 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.94 | mm | 0.0315 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.23 | mm | 0.0978 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.79 | mm | 0.0543 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 127.74 | mm | 1.02 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `f_element5` (calculated 165.655): printed 127.74 vs 165.66 from the table;
  near-zero-power element, sensitive to rounding.
