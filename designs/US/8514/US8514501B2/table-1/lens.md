# Miniature camera lens, 5 elements, 2.96 mm, f/2.27

- lens: US8514501B2/table-1
- source: US8514501B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.27
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.96 mm at f/2.27, with a half field
of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.56053 | 0.471 | 1.544 / 55.9 | element 1, asphere |
| 2 | -3.4277 | -0.031 | air | asphere |
| 3 | infinity | 0.081 | air | stop |
| 4 | -3.1112 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | -100 | 0.291 | air | asphere |
| 6 | -61.1592 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 7 | 4.0073 | 0.224 | air | asphere |
| 8 | -3.6956 | 0.742 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.60858 | 0.154 | air | asphere |
| 10 | -10.2053 | 0.323 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.73951 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.437 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.63234 | 2.79299E-01 | -5.95445E-01 | 9.11045E-01 | -1.16479E+00 | 2.99142E-01 | 1.89624E-01 | 0 |
| 2 | -47.698 | 8.63586E-02 | -2.19568E-01 | -3.9527E-01 | 1.59673E+00 | -2.4912E+00 | 1.41639E+00 | 0 |
| 4 | -40.5915 | 2.54635E-01 | -5.79541E-01 | 1.33309E+00 | -3.1376E+00 | 5.14231E+00 | -4.51671E+00 | 0 |
| 5 | -50 | 2.20905E-02 | -5.8511E-01 | 1.58396E+00 | -3.59516E+00 | 2.92942E+00 | -1.14527E+00 | 0 |
| 6 | -0.00000000000443769 | -7.02298E-01 | 5.36732E-01 | -4.65739E+00 | 1.18501E+01 | -9.85909E+00 | 0 | 0 |
| 7 | -43.2669 | -4.12376E-01 | 7.76021E-01 | -3.28316E+00 | 7.97495E+00 | -9.88916E+00 | 6.7089E+00 | -2.04553E+00 |
| 8 | -47.4683 | -2.46751E-01 | 6.96294E-01 | -1.39507E+00 | 1.41371E+00 | -4.37903E-01 | -1.12801E-01 | 0 |
| 9 | -3.31359 | -4.02688E-01 | 5.3805E-01 | -5.44598E-01 | 4.2784E-01 | -1.30749E-01 | 0 | 0 |
| 10 | -3.24994 | -2.4321E-01 | 1.68956E-01 | -2.21447E-02 | -4.04438E-02 | 2.36383E-02 | -3.82162E-03 | 0 |
| 11 | -6.77042 | -2.19011E-01 | 1.64993E-01 | -9.11143E-02 | 3.12686E-02 | -6.17947E-03 | 5.28438E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.04 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.02 | mm | 0.0402 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.87 | mm | 0.047 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.23 | mm | 0.00984 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.25 | mm | 0.01 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
