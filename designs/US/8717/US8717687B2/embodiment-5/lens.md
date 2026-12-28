# Miniature camera lens, 5 elements, 2.9 mm, f/1.75

- lens: US8717687B2/embodiment-5
- source: US8717687B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 1.75
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.9 mm at f/1.75, with a half field of 37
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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.173 | air | stop |
| 2 | 1.72517 | 0.559 | 1.544 / 55.9 | element 1, asphere |
| 3 | -79.3845 | 0.181 | air | asphere |
| 4 | 45.5565 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.39867 | 0.163 | air | asphere |
| 6 | 2.96441 | 0.521 | 1.544 / 55.9 | element 3, asphere |
| 7 | -187.2226 | -0.145 | air | asphere |
| 8 | infinity | 0.44 | air |  |
| 9 | -3.6319 | 0.536 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.71594 | 0.05 | air | asphere |
| 11 | -5.1568 | 0.613 | 1.544 / 55.9 | element 5, asphere |
| 12 | 0.86743 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.228 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.588454 | -3.72922E-02 | 1.16421E-01 | -4.89092E-01 | 6.96087E-01 | -4.01418E-01 | -1.04086E-01 | 8.3602E-04 |
| 3 | -1 | -4.34689E-02 | -1.45856E-01 | 1.96419E-01 | -5.4858E-01 | 7.4625E-01 | -8.59676E-01 | 4.67095E-01 |
| 4 | 10 | -2.42338E-01 | 1.52322E-01 | -4.6448E-01 | 8.91516E-01 | -1.40142E+00 | 9.04333E-01 | 4.48389E-03 |
| 5 | -9.18208 | -1.6895E-01 | 2.29567E-01 | -3.2104E-01 | 2.08766E-01 | -5.15254E-02 | -5.30798E-02 | 3.82126E-02 |
| 6 | -60.53 | 1.15704E-01 | -2.6761E-01 | 2.00361E-01 | -2.74508E-02 | -7.9805E-02 | -8.38114E-03 | 2.02454E-02 |
| 7 | -1 | -1.92444E-01 | 4.65231E-01 | -7.97091E-01 | 5.11173E-01 | -1.21986E-02 | -1.98598E-01 | 8.54452E-02 |
| 9 | 3.48637 | -3.16943E-01 | 6.09519E-01 | -5.35566E-01 | 1.84257E-01 | -4.80757E-02 | -1.39724E-02 | 1.04694E-02 |
| 10 | -3.27542 | -2.31577E-01 | 2.41338E-01 | -3.04666E-02 | -3.96223E-02 | 7.5508E-03 | 1.55473E-03 | 1.24712E-03 |
| 11 | -1 | 1.77846E-02 | -8.09759E-02 | 4.74353E-02 | -1.49073E-02 | 3.04018E-03 | -8.615E-04 | 2.78319E-04 |
| 12 | -6.05468 | -8.62843E-02 | 3.88939E-02 | -1.37532E-02 | 2.50448E-03 | -2.70144E-04 | 1.50657E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.11 | mm | 0.0249 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.97 | mm | 0.0318 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.37 | mm | 0.043 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.54 | mm | 0.0123 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.32 | mm | 0.0106 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
