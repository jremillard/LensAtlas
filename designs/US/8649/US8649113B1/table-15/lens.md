# Miniature camera lens, 5 elements, 1.82 mm, f/1.95

- lens: US8649113B1/table-15
- source: US8649113B1
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.82
- f_number: 1.95
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.82 mm at f/1.95, with a
half field of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.425 | 0.22 | 1.64 / 23.3 | element 1, asphere |
| 2 | 3.111 | 0.108 | air | asphere |
| 3 | infinity | -0.058 | air | stop |
| 4 | 1.273 | 0.425 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.915 | 0.27 | air | asphere |
| 6 | -1.427 | 0.22 | 1.64 / 23.3 | element 3, asphere |
| 7 | infinity | 0.06 | air | asphere |
| 8 | -2.654 | 0.562 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.558 | 0.03 | air | asphere |
| 10 | 1.155 | 0.376 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.469 | 0.45 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.2415 | -3.8794E-02 | 3.4248E-01 | -1.5333E+00 | 4.5717E+00 | -3.8141E+00 | 0 | 0 |
| 2 | -3.7352 | 9.1554E-02 | -4.2385E-01 | 9.7067E+00 | -4.3669E+01 | 9.9756E+01 | 0 | 0 |
| 4 | -2.2117 | 1.4911E-01 | -3.2616E-01 | 1.5391E+00 | -1.4863E+00 | 0 | 0 | 0 |
| 5 | -24.921 | -7.0087E-01 | 4.0807E-01 | -6.434E+00 | 1.3714E+01 | 0 | 0 | 0 |
| 6 | -7.9075 | -2.1212E+00 | 2.1723E+00 | -1.9919E+01 | 9.5386E+01 | -1.1524E+02 | 0 | 0 |
| 7 | 3 | -8.5466E-01 | 1.0275E+00 | -2.2851E-01 | 0 | 0 | 0 | 0 |
| 8 | 11.479 | 3.6193E-01 | -1.7654E+00 | 7.6836E+00 | -2.092E+01 | 3.7651E+01 | -3.8675E+01 | 1.6961E+01 |
| 9 | -2.0581 | -3.1121E-01 | -9.0946E-02 | 1.3648E+00 | -1.9941E+00 | 8.1631E-01 | 3.7906E+00 | -3.8064E+00 |
| 10 | -3.4524 | -9.5149E-01 | 1.5959E+00 | -1.8369E+00 | 1.496E+00 | -7.8164E-01 | 2.3266E-01 | -3.0162E-02 |
| 11 | -3.268 | -5.5387E-01 | 9.0404E-01 | -1.0319E+00 | 7.6333E-01 | -3.4968E-01 | 8.91E-02 | -9.5781E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -72.92 | mm | 0.583 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.82 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.23 | mm | 0.0178 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.83 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
