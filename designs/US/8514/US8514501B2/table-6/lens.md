# Miniature camera lens, 5 elements, 3.15 mm, f/2.6

- lens: US8514501B2/table-6
- source: US8514501B2
- example: Table 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.15
- f_number: 2.6
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.15 mm at f/2.6, with a half field
of 34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.128 | air | stop |
| 2 | 1.31554 | 0.618 | 1.544 / 55.9 | element 1, asphere |
| 3 | -4.9895 | 0.074 | air | asphere |
| 4 | -2.19286 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | -28.9687 | 0.275 | air | asphere |
| 6 | -38.6513 | 0.24 | 1.544 / 55.9 | element 3, asphere |
| 7 | 9.5116 | 0.175 | air | asphere |
| 8 | -2.47902 | 0.606 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.71469 | 0.232 | air | asphere |
| 10 | -5.7858 | 0.336 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.96463 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.271 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.72116 | 3.68309E-01 | -6.68373E-01 | 1.50809E+00 | -2.30038E+00 | 2.99135E-01 | 1.89622E-01 | 0 |
| 3 | -10.2735 | -1.26731E-01 | -4.50779E-01 | 1.08002E-01 | 1.93782E-01 | -2.4912E+00 | 1.41639E+00 | 0 |
| 4 | -0.0951866 | 3.51701E-02 | -2.76237E-01 | 7.93218E-01 | -3.7093E+00 | 5.14231E+00 | -4.51671E+00 | 0 |
| 5 | -30 | 8.05284E-02 | -1.62356E-01 | 1.8435E+00 | -3.82014E+00 | 2.9154E+00 | -1.14527E+00 | 0 |
| 6 | -30 | -7.23433E-01 | 8.59405E-01 | -4.31607E+00 | 1.19221E+01 | -9.84355E+00 | 0 | 0 |
| 7 | -0.00000000000000819502 | -5.18593E-01 | 8.39201E-01 | -3.35219E+00 | 8.02243E+00 | -9.8349E+00 | 6.65004E+00 | -2.04648E+00 |
| 8 | -29.9831 | -2.41614E-01 | 5.27011E-01 | -1.2269E+00 | 1.38975E+00 | -5.25859E-01 | -1.28118E-01 | 0 |
| 9 | -3.51335 | -3.68127E-01 | 5.09791E-01 | -5.45468E-01 | 4.19705E-01 | -1.26271E-01 | 0 | 0 |
| 10 | 0 | -2.93435E-01 | 1.54769E-01 | -1.2588E-02 | -3.2995E-02 | 2.43339E-02 | -5.22732E-03 | 0 |
| 11 | -8.42989 | -2.28421E-01 | 1.56598E-01 | -8.50562E-02 | 2.99631E-02 | -6.35918E-03 | 6.0526E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.15 | mm | 0.0126 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.98 | mm | 0.0158 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.76 | mm | 0.0301 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14 | mm | 0.112 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.52 | mm | 0.0122 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
