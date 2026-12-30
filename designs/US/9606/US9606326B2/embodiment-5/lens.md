# Wide-angle lens, 6 elements, 3.829 mm, f/2

- lens: US9606326B2/embodiment-5
- source: US9606326B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.829
- f_number: 2
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.829 mm at f/2,
with a half field of 45 degrees.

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
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1775 | air | stop |
| 2 | 2.45163 | 0.45637 | 1.565 / 58 | element 1, asphere |
| 3 | 7.59396 | 0.605272 | air | asphere |
| 4 | 9.20477 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.10191 | 0.081038 | air | asphere |
| 6 | 8.26682 | 0.719611 | 1.565 / 58 | element 3, asphere |
| 7 | -25.5153 | 0.284103 | air | asphere |
| 8 | -4.11016 | 0.741233 | 1.565 / 58 | element 4, asphere |
| 9 | -1.10031 | 0.057491 | air | asphere |
| 10 | -0.85234 | 0.399406 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.10975 | 0.05 | air | asphere |
| 12 | 2.19753 | 0.892119 | 1.583 / 30.2 | element 6, asphere |
| 13 | 1.01907 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.566912 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.708971 | 5.68782E-02 | -2.72634E-02 | 1.56637E-02 | -1.0794E-02 | 0 | 0 |
| 3 | 0.236639 | -8.7218E-03 | -1.65776E-02 | 9.45562E-03 | -1.2264E-02 | 0 | 0 |
| 4 | -50 | -5.79389E-02 | -1.05562E-02 | -4.35616E-03 | -9.04232E-03 | 0 | 0 |
| 5 | -21.082087 | -4.23936E-02 | 1.34494E-02 | -1.28797E-02 | 2.26051E-03 | 0 | 0 |
| 6 | -50 | -4.73933E-02 | 9.53978E-03 | 4.18082E-03 | -1.93654E-03 | 0 | 0 |
| 7 | 50 | -3.10471E-02 | -4.27521E-03 | -1.11608E-03 | -1.32017E-03 | 0 | 0 |
| 8 | -8.505141 | -3.65336E-02 | -7.29941E-04 | -2.04864E-03 | -1.32217E-03 | 0 | 0 |
| 9 | -3.098627 | -5.89622E-02 | 8.52552E-04 | 2.33099E-03 | -5.25962E-04 | 0 | 0 |
| 10 | -3.307933 | -3.67097E-02 | 5.6689E-03 | -2.7115E-04 | -2.03627E-04 | -4.1855E-05 | -6.1209E-05 |
| 11 | -2.9653 | -1.31097E-02 | 8.71373E-04 | -4.86806E-04 | -9.68878E-05 | -1.1345E-05 | 1.12028E-05 |
| 12 | -18.96969 | -2.07599E-02 | 1.4551E-03 | -5.43436E-04 | 2.94367E-05 | 1.91096E-05 | -2.29183E-06 |
| 13 | -4.723456 | -1.62875E-02 | 2.12529E-03 | -2.26702E-04 | 2.29245E-06 | 1.26375E-06 | -7.06526E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8293 | mm | 0.0153 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.2089 | mm | 0.0497 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.5891 | mm | 0.0927 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.1367 | mm | 0.0891 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.4422 | mm | 0.0195 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.5421 | mm | 0.116 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.5196 | mm | 0.0362 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 9, 10 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
