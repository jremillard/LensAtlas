# Miniature camera lens, 6 elements, 3.36 mm, f/2.5

- lens: US8390940B2/embodiment-3
- source: US8390940B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- f_number: 2.5
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.36 mm at f/2.5, with a
half field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop |
| 2 | 1.86242 | 0.613 | 1.544 / 55.9 | element 1, asphere |
| 3 | -4.6954 | 0.077 | air | asphere |
| 4 | 107.4095 | 0.235 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.8089 | 0.148 | air | asphere |
| 6 | -9.209 | 0.33 | 1.544 / 55.9 | element 3, asphere |
| 7 | -13.7149 | 0.115 | air | asphere |
| 8 | 7.8157 | 0.235 | 1.544 / 55.9 | element 4, asphere |
| 9 | 5.72 | 0.169 | air | asphere |
| 10 | -4.8994 | 0.389 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.77925 | 0.099 | air | asphere |
| 12 | -170.722 | 0.467 | 1.53 / 55.8 | element 6, asphere |
| 13 | 0.84927 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.587 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.21551 | 5.52296E-03 | -8.32592E-02 | 1.59944E-01 | -3.49912E-01 | -8.63381E-02 | 0 | 0 |
| 3 | 1.20839 | -5.05493E-02 | -3.76059E-01 | 2.16474E-01 | -2.52349E-01 | 8.29004E-02 | 0 | 0 |
| 4 | -1 | -1.16155E-01 | -3.90162E-01 | -1.30621E-01 | 2.80938E-01 | -1.23861E-01 | 0 | 0 |
| 5 | -2.6522 | -4.42843E-02 | -1.98292E-01 | 4.08081E-02 | -6.14932E-02 | 5.39073E-02 | 0 | 0 |
| 6 | -1 | -2.63666E-02 | -4.98178E-02 | 4.86535E-02 | 7.75483E-02 | -4.25002E-03 | 0 | 0 |
| 7 | -1 | -5.15704E-02 | -1.11999E-01 | -4.16456E-02 | 3.30759E-03 | 7.30652E-02 | 0 | 0 |
| 8 | -1 | -1.6369E-01 | -1.83122E-02 | 3.23469E-02 | -2.15157E-01 | 4.63082E-02 | 0 | 0 |
| 9 | -1 | -2.06562E-01 | -8.98626E-02 | -8.4484E-02 | 6.65211E-02 | 8.52761E-02 | 0 | 0 |
| 10 | 18.3417 | 4.43442E-02 | -2.41806E-01 | 8.48751E-01 | -2.46022E+00 | 3.68492E+00 | -2.56186E+00 | 6.69751E-01 |
| 11 | -3.17483 | -5.99222E-02 | 4.6416E-02 | 3.60941E-01 | -2.91794E-01 | -6.13306E-02 | 1.22712E-01 | -3.26883E-02 |
| 12 | 3 | -3.52622E-01 | 4.12293E-01 | -3.53899E-01 | 1.89194E-01 | -5.47581E-02 | 1.05853E-02 | -1.82242E-03 |
| 13 | -6.50584 | -2.29451E-01 | 2.23037E-01 | -1.69827E-01 | 8.37263E-02 | -2.55273E-02 | 4.32667E-03 | -3.11165E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.55 | mm | 0.0364 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -52.88 | mm | 0.423 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -40.82 | mm | 0.327 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.59 | mm | 0.0127 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
