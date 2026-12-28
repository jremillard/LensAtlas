# Miniature camera lens, 5 elements, 2.72 mm, f/2.8

- lens: US8531786B2/table-16
- source: US8531786B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: 2.8
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical system for imaging pickup".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.72 mm at f/2.8, with a half field
of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.1818 | 0.423 | 1.535 / 56.3 | element 1, asphere |
| 2 | -1.43877 | -0.06 | air | asphere |
| 3 | infinity | 0.357 | air | stop |
| 4 | -12.5 | 0.265 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.46784 | 0.205 | air | asphere |
| 6 | 2.86795 | 0.43 | 1.535 / 56.3 | element 3, asphere |
| 7 | 10 | 0.311 | air | asphere |
| 8 | -3.0812 | 0.723 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.74219 | 0.191 | air | asphere |
| 10 | 1.86476 | 0.358 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.61586 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.288 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 50 | -1.83589E-01 | -1.27966E-01 | -1.10772E-01 | -3.2881E-01 | 1.03972E+00 | -1.97349E+00 |
| 2 | -2.62383 | -1.2334E-01 | -1.50107E-01 | -2.12846E-01 | 3.91032E-01 | 2.80533E-01 | -1.04942E+00 |
| 4 | 3 | 1.06835E-01 | -3.45678E-01 | 3.27273E-01 | 3.63783E-01 | -2.32682E+00 | 2.63146E+00 |
| 5 | -8.44258 | 7.45311E-03 | -8.76993E-02 | 1.20798E-01 | -2.1283E-01 | 6.70465E-02 | 7.92465E-02 |
| 6 | -20 | -1.10394E-01 | -5.61671E-02 | 2.56874E-01 | -2.70683E-01 | 1.05955E-01 | 0 |
| 7 | -3.43437 | -1.33788E-01 | -7.57646E-02 | 1.36176E-01 | -8.85539E-02 | 2.6134E-02 | 0 |
| 8 | 4.35456 | 5.94254E-02 | 6.96701E-02 | -2.16913E-01 | 3.05901E-01 | -1.70856E-01 | 3.59974E-02 |
| 9 | -3.2921 | -1.29128E-01 | 1.34875E-01 | -1.08603E-01 | 7.38133E-02 | -1.55639E-02 | 6.35119E-04 |
| 10 | -1 | -1.66421E-01 | -6.47463E-03 | 2.19366E-02 | -7.0372E-03 | -1.35853E-03 | 7.08554E-04 |
| 11 | -3.22044 | -1.06229E-01 | 4.01588E-02 | -1.25954E-02 | 2.01455E-03 | -1.6017E-04 | 1.40774E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.0109 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.15 | mm | 0.0252 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.37 | mm | 0.059 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.91 | mm | 0.0153 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
