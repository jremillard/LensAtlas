# Wide-angle lens, 6 elements, 2.27 mm, f/2.4

- lens: US10073248B2/embodiment-8
- source: US10073248B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.27
- f_number: 2.4
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.27 mm at f/2.4, with a half field of 55 degrees.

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
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 0.673 | 1.544 / 56 | element 1, asphere |
| 2 | 2.724 | 0.458 | air | asphere |
| 3 | infinity | 0.027 | air | stop |
| 4 | -42.459 | 0.21 | 1.639 / 23.3 | element 2, asphere |
| 5 | 122.022 | 0.108 | air | asphere |
| 6 | -5.579 | 0.65 | 1.544 / 56 | element 3, asphere |
| 7 | -1.503 | 0.03 | air | asphere |
| 8 | 3.5 | 1.185 | 1.544 / 56 | element 4, asphere |
| 9 | -1.144 | 0.092 | air | asphere |
| 10 | -1.056 | 0.335 | 1.639 / 23.3 | element 5, asphere |
| 11 | -3.163 | 1.071 | air | asphere |
| 12 | 1.742 | 0.399 | 1.639 / 23.3 | element 6, asphere |
| 13 | 1.256 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.188 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -46.816 | 1.569E-01 | -9.6174E-02 | 7.292E-02 | -3.776E-02 | 1.2407E-02 | -1.8895E-03 | 0 |
| 2 | -12.731 | 4.3043E-01 | 1.8588E-02 | -7.9239E-01 | 2.7926E+00 | -2.5621E+00 | 0 | 0 |
| 4 | -10.079 | 7.8179E-02 | -2.1677E-01 | -5.2138E-01 | -2.0602E-01 | 0 | 0 | 0 |
| 5 | 91.922 | 2.1229E-01 | 1.1627E-01 | -1.4475E+00 | 2.1573E+00 | -1.3624E+00 | 0 | 0 |
| 6 | -90 | 4.7441E-02 | 2.7959E-01 | -3.3022E-01 | 1.2461E-01 | 2.3031E-02 | 0 | 0 |
| 7 | -0.51338 | -1.465E-01 | 5.1975E-02 | 9.1738E-02 | -2.5074E-01 | 2.2217E-01 | 0 | 0 |
| 8 | -8.6851 | -4.2194E-02 | 9.7518E-02 | -1.1156E-01 | 6.1521E-02 | -1.2532E-02 | 0 | 0 |
| 9 | -0.50667 | 4.1136E-01 | -5.6652E-01 | 4.2302E-01 | -1.6318E-01 | 2.987E-02 | 0 | 0 |
| 10 | -2.9673 | 2.1689E-01 | -3.3425E-01 | 2.6614E-01 | -1.522E-01 | 5.9676E-02 | -1.0313E-02 | 0 |
| 11 | -1.8174 | 3.7993E-02 | 9.5318E-02 | -5.9917E-02 | 4.5946E-03 | 1.0187E-02 | -4.549E-03 | 6.0313E-04 |
| 12 | -23.954 | 2.7413E-02 | -5.4917E-01 | 6.2523E-01 | -3.9032E-01 | 1.3884E-01 | -2.5491E-02 | 1.8654E-03 |
| 13 | -1.27 | -2.8479E-01 | 1.0662E-01 | -1.5683E-02 | -4.5451E-03 | 2.2536E-03 | -3.5017E-04 | 1.9665E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.27 | mm | 0.00908 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.15 | mm | 0.0412 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -49.29 | mm | 0.394 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.58 | mm | 0.0286 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.74 | mm | 0.0139 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.65 | mm | 0.0212 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.34 | mm | 0.0827 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
