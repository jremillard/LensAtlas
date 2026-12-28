# Miniature camera lens, 7 elements, 4.596 mm, f/1.8

- lens: US9348113B2/table-15
- source: US9348113B2
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.596
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.596 mm at
f/1.8, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.63591 | 0.511837 | 1.607 / 26.6 | element 1, asphere |
| 2 | -8.26026 | 0.563369 | air | asphere |
| 3 | infinity | 0.272998 | air | stop |
| 4 | -4.10286 | 1.24021 | 1.565 / 58 | element 2, asphere |
| 5 | -2.52281 | 0.057642 | air | asphere |
| 6 | -2.43813 | 0.416132 | 1.65 / 21.4 | element 3, asphere |
| 7 | -2.78444 | 0.05 | air | asphere |
| 8 | 4.24762 | 2.367965 | 1.565 / 58 | element 4, asphere |
| 9 | -14.2246 | 0.05 | air | asphere |
| 10 | 20.25813 | 0.2 | 1.65 / 21.4 | element 5, asphere |
| 11 | 3.41724 | 0.527712 | air | asphere |
| 12 | 9.26516 | 1.344486 | 1.565 / 58 | element 6, asphere |
| 13 | -7.5548 | 1.851024 | air | asphere |
| 14 | -2.69118 | 0.246626 | 1.607 / 26.6 | element 7, asphere |
| 15 | -13.139 | 0.15 | air | asphere |
| 16 | infinity | 0.15 | 1.517 / 64.2 |  |
| 17 | infinity | -0.01229 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -33.312145 | 1.26272E-02 | 1.29612E-03 | -3.52645E-04 | 3.52569E-05 | 0 | 0 |
| 2 | -50 | 2.03915E-02 | 1.44214E-03 | -3.02866E-05 | 1.35388E-05 | 0 | 0 |
| 4 | -0.332792 | 4.18954E-03 | -4.86569E-03 | 7.1182E-04 | -3.28977E-04 | 0 | 0 |
| 5 | 0.043896 | 3.10064E-03 | -1.05746E-03 | 1.31428E-04 | -1.63946E-04 | 0 | 0 |
| 6 | -0.093202 | 2.07007E-04 | 1.64521E-03 | -5.65034E-05 | -1.51193E-04 | 0 | 0 |
| 7 | 0.285506 | 1.9495E-03 | 1.349E-03 | -1.42647E-05 | -1.86006E-05 | 0 | 0 |
| 8 | -0.380699 | -1.32802E-03 | 1.29019E-04 | 1.07233E-06 | -2.0688E-06 | 0 | 0 |
| 9 | 10.93499 | -1.67996E-03 | -1.31982E-04 | -3.1939E-06 | 7.41371E-07 | 0 | 0 |
| 10 | 19.290896 | 1.12998E-03 | -1.90833E-04 | -3.15177E-05 | -2.34346E-06 | 6.204E-08 | 6.9355E-08 |
| 11 | -0.0723 | -1.31585E-03 | 1.6769E-04 | 4.13457E-05 | -1.30149E-06 | -1.68471E-07 | -1.77237E-08 |
| 12 | 3.233085 | 1.93655E-03 | 3.82824E-04 | 1.75911E-05 | 1.94706E-06 | 1.15194E-07 | 1.4532E-08 |
| 13 | -11.778797 | 2.30335E-03 | 6.90805E-04 | 1.4871E-05 | -5.99541E-06 | -5.6158E-07 | 1.94347E-07 |
| 14 | 0.194169 | 2.04449E-03 | 8.69537E-04 | -2.69239E-04 | 2.89014E-05 | 1.71797E-06 | -7.235E-07 |
| 15 | -50 | 1.59526E-03 | -1.68389E-03 | 4.04352E-05 | 9.78632E-07 | -7.92755E-08 | -1.35502E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5959 | mm | 0.0184 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -241.082 | mm | 1.93 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.0344 | mm | 0.0723 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -57.2659 | mm | 0.458 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.0701 | mm | 0.0486 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.3537 | mm | 0.0508 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.5843 | mm | 0.0607 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.6257 | mm | 0.045 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
