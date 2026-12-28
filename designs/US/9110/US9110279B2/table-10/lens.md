# Miniature camera lens, 6 elements, 4.22 mm, f/2.8

- lens: US9110279B2/table-10
- source: US9110279B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 2.8
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system for
pickup". It has 6 elements and 12 aspheric surfaces. The focal length is 4.22 mm at f/2.8, with a
half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.414 | 0.565 | 1.514 / 56.8 | element 1, asphere |
| 2 | 85.859 | 0.024 | air | asphere |
| 3 | infinity | 0.051 | air | stop |
| 4 | -36.468 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | 5.782 | 0.5 | air | asphere |
| 6 | -17.86 | 0.281 | 1.634 / 23.8 | element 3, asphere |
| 7 | 8.693 | 0.15 | air | asphere |
| 8 | -2.636 | 0.447 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.84 | 0.22 | air | asphere |
| 10 | 500 | 0.414 | 1.607 / 26.6 | element 5, asphere |
| 11 | -3.542 | 0.631 | air | asphere |
| 12 | -3.124 | 0.35 | 1.535 / 56.3 | element 6, asphere |
| 13 | 3.578 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.323 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.5624 | 2.4787E-01 | -2.0887E-01 | 2.3463E-01 | -1.9435E-01 | 7.2705E-02 | -2.8006E-02 |
| 2 | -1 | -1.7107E-02 | 5.0825E-02 | -1.7868E-01 | 4.0279E-01 | -5.6245E-01 | 3.1869E-01 |
| 4 | -1 | 8.0774E-03 | 3.1548E-02 | 3.1104E-01 | -9.8655E-01 | 1.4157E+00 | -6.9992E-01 |
| 5 | -1 | 1.4983E-02 | 6.3713E-02 | 1.1562E-01 | -3.3194E-01 | 4.5415E-01 | -1.1422E-01 |
| 6 | -1 | -2.8974E-01 | -1.2566E-01 | 3.388E-01 | -5.9652E-01 | 3.5194E-01 | 0 |
| 7 | -20 | -1.8518E-01 | -5.0773E-02 | 7.2881E-02 | -8.454E-02 | 4.9473E-02 | 0 |
| 8 | 3.9266 | 9.3087E-02 | 4.8408E-03 | -2.1518E-01 | 3.1606E-01 | -1.763E-01 | 3.9988E-02 |
| 9 | 0.095027 | -2.2955E-02 | 1.6954E-02 | 1.3002E-02 | -4.1165E-04 | 0 | 0 |
| 10 | -10 | -7.8189E-02 | -1.118E-02 | -1.0641E-02 | 6.2148E-03 | 0 | 0 |
| 11 | -70.617 | -1.3595E-01 | 1.3529E-01 | -1.3742E-01 | 6.8595E-02 | -1.4644E-02 | 1.0742E-03 |
| 12 | -1 | -4.6019E-02 | -1.9341E-02 | 1.2468E-02 | -1.0104E-03 | -1.5312E-04 | 1.5039E-05 |
| 13 | -0.10828 | -9.5383E-02 | 2.1089E-02 | -6.2015E-03 | 1.5183E-03 | -2.3995E-04 | 1.5828E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.66 | mm | 0.0613 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.19 | mm | 0.0735 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.53 | mm | 0.0762 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.79 | mm | 0.0463 | printed | TABLE-US-00010 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.06 | mm | 0.0245 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
