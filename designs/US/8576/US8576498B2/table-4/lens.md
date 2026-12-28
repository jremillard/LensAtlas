# Miniature camera lens, 5 elements, 3.82 mm, f/2.7

- lens: US8576498B2/table-4
- source: US8576498B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.7
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm at f/2.7, with a half field of
30.6 degrees.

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
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.932066 | 0.626 | 1.53 / 55.8 | element 1, asphere |
| 2 | -17.003581 | 0.085 | air | asphere |
| 3 | infinity | -0.015 | air | stop |
| 4 | 3.714753 | 0.421 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.563196 | 0.24 | air | asphere |
| 6 | -11.121554 | 0.872 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.48501 | 0.424 | air | asphere |
| 8 | -1.484687 | 0.521 | 1.614 / 25.6 | element 4, asphere |
| 9 | -2.098129 | 0.209 | air | asphere |
| 10 | 2.467793 | 0.678 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.287251 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.879814 | 1.00962E-02 | 1.89016E-02 | -2.07038E-02 | 4.04248E-02 | -1.66532E-02 | 0 | 0 |
| 2 | 15.1889 | 2.56148E-02 | 5.49516E-02 | 8.76055E-03 | -1.8261E-01 | 1.36627E-01 | 0 | 0 |
| 4 | -4.26992 | -1.26347E-01 | 1.28281E-01 | -2.10163E-01 | 1.06085E-01 | -7.78112E-02 | 0 | 0 |
| 5 | 0.061709 | -1.69485E-01 | 9.13251E-02 | -5.96734E-02 | -8.38859E-02 | 1.65806E-01 | 0 | 0 |
| 6 | -8.63667 | -8.04247E-02 | -2.48673E-01 | 7.78747E-01 | -1.75607E+00 | 1.31398E+00 | 0 | 0 |
| 7 | -2.50005 | -1.11832E-01 | -6.83402E-02 | 1.93789E-02 | 1.02152E-02 | -3.04254E-02 | 0 | 0 |
| 8 | -7.94553 | -2.68504E-02 | -5.95036E-02 | 8.09953E-02 | -1.93743E-02 | -1.24281E-02 | 5.78229E-03 | 0 |
| 9 | -9.46981 | -1.83884E-02 | -3.35763E-02 | 7.43222E-02 | -4.56612E-02 | 1.24099E-02 | -1.069E-03 | 0 |
| 10 | -15.3814 | -2.18667E-01 | 2.89255E-02 | 1.60019E-02 | -5.43808E-03 | -2.5482E-03 | -1.07278E-04 | 4.3816E-05 |
| 11 | -5.43399 | -1.0914E-01 | 3.58957E-02 | -8.47671E-03 | 6.2723E-04 | 5.61759E-05 | -1.63681E-05 | 6.91035E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.61 | mm | 0.0369 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.22 | mm | 0.0978 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.29 | mm | 0.0503 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
