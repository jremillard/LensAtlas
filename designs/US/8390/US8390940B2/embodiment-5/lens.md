# Miniature camera lens, 6 elements, 2.75 mm, f/2.45

- lens: US8390940B2/embodiment-5
- source: US8390940B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 2.45
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.75 mm at f/2.45, with a
half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.15506 | 0.38 | 1.544 / 55.9 | element 1, asphere |
| 2 | 57.4695 | 0.03 | air | asphere |
| 3 | infinity | 0.063 | air | stop |
| 4 | -21.8107 | 0.16 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.69065 | 0.115 | air | asphere |
| 6 | 5.863 | 0.2 | 1.583 / 30.2 | element 3, asphere |
| 7 | 4.8978 | 0.125 | air | asphere |
| 8 | 2.11428 | 0.242 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.24986 | 0.258 | air | asphere |
| 10 | -4.2312 | 0.397 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.89838 | 0.406 | air | asphere |
| 12 | -17.1682 | 0.22 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.03539 | 0.3 | air | asphere |
| 14 | infinity | 0.242 | 1.517 / 64.2 |  |
| 15 | infinity | 0.213 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.336585 | 5.53275E-02 | 3.91262E-02 | 1.16589E-01 | -8.28268E-02 | 5.59485E-02 | 0 | 0 |
| 2 | 50 | 8.4071E-02 | -4.32736E-02 | 0 | 0 | 0 | 0 | 0 |
| 4 | -90 | -3.98789E-02 | 1.14342E-01 | 0 | 0 | 0 | 0 | 0 |
| 5 | -19.634 | -1.14609E-01 | -3.04905E-01 | 8.045E-01 | -1.43092E+00 | 1.92054E+00 | 0 | 0 |
| 6 | -19.243 | -2.5548E-01 | -8.20603E-01 | 1.14852E-01 | 6.27369E-01 | 1.9371E+00 | 0 | 0 |
| 7 | 26.7017 | -1.3175E-01 | -1.57994E-01 | 2.90548E-01 | -4.65602E-02 | 5.0153E-01 | 0 | 0 |
| 8 | -26.73 | -1.34437E-01 | 1.27112E-02 | 2.29231E-01 | -3.9614E-02 | -2.59617E-01 | 0 | 0 |
| 9 | -30.5808 | -8.59517E-02 | -1.1471E-01 | 1.66138E-02 | 6.90377E-02 | 5.32411E-03 | 0 | 0 |
| 10 | 16.4379 | -4.2253E-02 | 5.34446E-02 | 1.42779E+00 | -5.46141E+00 | 8.97901E+00 | -7.67133E+00 | 2.70936E+00 |
| 11 | -3.17626 | -1.72389E-01 | 7.38812E-02 | 6.4516E-01 | -6.3009E-01 | -1.56643E-01 | 3.67541E-01 | -1.07363E-01 |
| 12 | 1 | -5.70447E-01 | 7.24075E-01 | -6.3629E-01 | 3.84191E-01 | -1.4601E-01 | 3.14902E-02 | -2.93293E-03 |
| 13 | -7.40248 | -3.08712E-01 | 3.33439E-01 | -3.04526E-01 | 1.78415E-01 | -6.46376E-02 | 1.29462E-02 | -1.09379E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.011 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.68 | mm | 0.0294 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -55.21 | mm | 0.442 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 39.58 | mm | 0.317 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.01 | mm | 0.0161 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.79 | mm | 0.0143 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
