# Miniature camera lens, 5 elements, 2.94 mm, f/2.07

- lens: US8675289B2/embodiment-9
- source: US8675289B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.07
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.94 mm at f/2.07, with a
half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.163 | air | stop |
| 2 | 1.36588 | 0.455 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.515 | 0.175 | air | asphere |
| 4 | 4.1947 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.69038 | 0.126 | air | asphere |
| 6 | 4.7708 | 0.354 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.24861 | 0.395 | air | asphere |
| 8 | -0.63162 | 0.26 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.7422 | 0.03 | air | asphere |
| 10 | 2.24473 | 0.852 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.17801 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.205248 | -1.74279E-03 | -4.43386E-02 | -8.55116E-02 | 5.15869E-01 | -1.10184E+00 | 8.55185E-02 | 0 |
| 3 | -28.1262 | -1.86875E-01 | 1.49446E-01 | -5.16928E-01 | 1.1255E-01 | 2.45858E-02 | -1.22676E-01 | 0 |
| 4 | -90 | -4.94358E-01 | 7.663E-01 | -1.68079E+00 | 1.39654E+00 | -4.66057E-02 | 7.84949E-02 | 0 |
| 5 | -18.8296 | -2.33795E-01 | 4.08113E-01 | -5.4669E-01 | 1.12255E-01 | -3.7384E-02 | 1.52831E-02 | 0 |
| 6 | -90 | -2.1828E-01 | 2.81806E-02 | 6.3622E-01 | -4.07933E-01 | -1.70491E+00 | 2.94968E+00 | -1.818E+00 |
| 7 | 2.2617 | -1.15231E-01 | -2.34306E-03 | 1.08988E-01 | 6.25615E-01 | -5.25303E-01 | -2.83428E-05 | 0 |
| 8 | -2.35496 | 1.24075E-01 | -7.77027E-01 | 1.34947E+00 | -1.1109E+00 | 1.89653E-01 | 4.02431E-01 | -4.23905E-01 |
| 9 | -0.755339 | 4.58994E-01 | -3.68514E-01 | 1.34232E-01 | 2.14392E-01 | -1.27683E-01 | -1.59697E-01 | 1.33108E-01 |
| 10 | -20.6502 | -2.39529E-01 | 1.0374E-01 | -4.96521E-02 | 1.21381E-02 | 5.31833E-03 | -4.75049E-04 | -6.22991E-04 |
| 11 | -8.01449 | -9.54901E-02 | 4.41261E-02 | -2.07573E-02 | 5.93182E-03 | -9.41511E-04 | 6.12254E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.6 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -80.2 | mm | 0.642 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.34 | mm | 0.0507 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
