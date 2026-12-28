# Miniature camera lens, 5 elements, 3.49 mm, f/2.75

- lens: US8896936B2/embodiment-5
- source: US8896936B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.49
- f_number: 2.75
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.49 mm at f/2.75, with a
half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.305 | 0.541 | 1.544 / 55.9 | element 1, asphere |
| 3 | -17.361 | 0.177 | air | asphere |
| 4 | -3.01 | 0.435 | 1.65 / 21.4 | element 2, asphere |
| 5 | 19.724 | 0.322 | air | asphere |
| 6 | -37.222 | 0.768 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.317 | 0.457 | air | asphere |
| 8 | -0.395 | 0.25 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.696 | 0.045 | air | asphere |
| 10 | -18.4 | 0.38 | 1.544 / 55.9 | element 5, asphere |
| 11 | -4.582 | 0.3 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.082923 | -2.0483E-02 | -1.3921E-02 | -6.4883E-02 | -2.6477E-01 | -1.0428E-01 | 0 | 0 |
| 3 | 0 | -1.0089E-01 | -2.1094E-01 | 5.0853E-02 | -2.3386E-01 | 1.138E-02 | 0 | 0 |
| 4 | -1 | -5.8543E-02 | -1.0198E-02 | -1.0093E-01 | 2.7512E-01 | 3.0391E-02 | 0 | 0 |
| 5 | -1 | 3.4329E-02 | 1.7311E-01 | -2.6439E-01 | 3.7295E-01 | 9.6936E-02 | 0 | 0 |
| 6 | -1.3815 | -1.4689E-01 | -5.9679E-02 | -2.5169E-01 | 2.937E-01 | -1.2824E-01 | -1.4277E-01 | -2.8356E-01 |
| 7 | -0.067229 | -7.0354E-02 | -1.0453E-01 | 5.8268E-02 | 5.8368E-02 | -3.8463E-02 | 0 | 0 |
| 8 | -1.136 | 2.6405E-01 | -5.6844E-02 | -1.3166E-02 | 1.2988E-02 | 3.4133E-03 | 0 | 0 |
| 9 | -1.2115 | 1.9681E-01 | -6.9403E-03 | -2.5547E-02 | -2.9189E-03 | 3.1107E-03 | 0 | 0 |
| 10 | 0 | -5.3221E-02 | -2.8678E-02 | 2.1402E-04 | 2.2242E-03 | -4.8446E-05 | 0 | 0 |
| 11 | -85 | 2.2736E-02 | -3.1351E-02 | 6.1737E-04 | 5.9268E-04 | -4.7831E-05 | 5.9645E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.49 | mm | 0.014 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.25 | mm | 0.018 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.37 | mm | 0.019 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.11 | mm | 0.0889 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
