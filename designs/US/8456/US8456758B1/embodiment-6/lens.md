# Miniature camera lens, 5 elements, 3.53 mm, f/2.75

- lens: US8456758B1/embodiment-6
- source: US8456758B1
- example: Embodiment 6, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.75
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.53 mm at f/2.75, with a half field
of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.72885 | 0.495 | 1.53 / 55.8 | element 1, asphere |
| 2 | -121.1184 | 0 | air | asphere |
| 3 | infinity | 0.256 | air | stop |
| 4 | -3.5385 | 0.304 | 1.65 / 21.4 | element 2, asphere |
| 5 | -23.8095 | 0.336 | air | asphere |
| 6 | -4.3306 | 0.296 | 1.53 / 55.8 | element 3, asphere |
| 7 | -2.15086 | 0.37 | air | asphere |
| 8 | -1.74342 | 0.577 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.17809 | 0.131 | air | asphere |
| 10 | 2.10375 | 0.669 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.88284 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.337 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.14787 | 2.41666E-02 | -7.6123E-02 | 1.86955E-01 | -3.16234E-01 | 0 | 0 | 0 |
| 2 | -90 | -4.80522E-02 | -1.60052E-01 | 1.47319E-01 | -2.54435E-01 | 0 | 0 | 0 |
| 4 | -26.1638 | -1.26742E-01 | 1.33457E-02 | -1.06051E-01 | 0 | 0 | 0 | 0 |
| 5 | -90 | -9.86815E-03 | 3.98519E-02 | -4.79704E-02 | 0 | 0 | 0 | 0 |
| 6 | -2.3186 | -1.01332E-01 | 2.43875E-02 | 7.96562E-02 | -1.42463E-02 | 0 | 0 | 0 |
| 7 | -1.0221 | -1.66005E-02 | -2.37179E-02 | 1.92866E-02 | 4.69984E-02 | 0 | 0 | 0 |
| 8 | 0.180595 | 2.33234E-01 | -1.70606E-01 | 1.16136E-01 | -5.28968E-02 | 1.14457E-02 | 0 | 0 |
| 9 | -1.55862 | 7.19218E-02 | -5.09643E-03 | 4.59311E-03 | -1.04609E-02 | 7.84549E-03 | -2.66431E-03 | 3.12531E-04 |
| 10 | -16.9503 | -1.23481E-01 | 5.9921E-02 | -1.35426E-02 | 1.67049E-03 | -1.00866E-04 | 1.59975E-06 | 0 |
| 11 | -4.40788 | -6.44247E-02 | 2.36153E-02 | -5.15596E-03 | 6.31833E-04 | -3.7622E-05 | 7.75331E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.44 | mm | 0.0515 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.7 | mm | 0.0616 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.46 | mm | 0.0277 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
