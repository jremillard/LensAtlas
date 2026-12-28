# Miniature camera lens, 5 elements, 3.04 mm, f/2.2

- lens: US8649113B1/table-30
- source: US8649113B1
- example: Table 30, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2.2
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.04 mm at f/2.2, with a
half field of 41.7 degrees.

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
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.055 | air | stop |
| 2 | 2.172 | 0.23 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.574 | 0.05 | air | asphere |
| 4 | 1.527 | 0.644 | 1.544 / 55.9 | element 2, asphere |
| 5 | -10.421 | 0.256 | air | asphere |
| 6 | infinity | 0.305 | 1.634 / 23.8 | element 3, asphere |
| 7 | 4.154 | 0.344 | air | asphere |
| 8 | -2.372 | 0.714 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.757 | 0.05 | air | asphere |
| 10 | 3.45 | 0.589 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.76 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.254 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -21.507 | 1.2869E-01 | -4.2342E-01 | 6.6151E-01 | -8.1372E-01 | 3.9825E-01 | -3.2414E-02 |
| 3 | -2.1945 | -3.042E-01 | 2.3683E-01 | -6.1435E-01 | 6.7602E-01 | -3.1277E-01 | 1.1884E-01 |
| 4 | -3.9639 | -9.5988E-02 | 1.4597E-02 | 1.8631E-02 | -6.431E-01 | 9.2599E-01 | -3.3914E-01 |
| 5 | 50 | -1.6547E-01 | -7.9649E-02 | 1.924E-01 | -6.0812E-01 | 6.3074E-01 | -2.1735E-01 |
| 6 | -1 | -4.0087E-01 | -5.5343E-02 | -1.7538E-01 | 6.6666E-01 | -3.5774E-01 | 0 |
| 7 | -41.459 | -1.0923E-01 | -8.4051E-02 | 1.6376E-01 | -5.2108E-02 | -9.3755E-03 | 0 |
| 8 | 0.27399 | 7.6372E-02 | 7.2151E-02 | -2.6194E-01 | 2.6011E-01 | -1.1086E-01 | 1.4421E-02 |
| 9 | -3.304 | -2.1082E-01 | 2.188E-01 | -1.7326E-01 | 6.7265E-02 | 7.2355E-03 | -5.4683E-03 |
| 10 | -10.696 | -9.431E-02 | 7.3439E-03 | 7.0656E-03 | -1.5038E-03 | -1.2099E-04 | 4.0787E-05 |
| 11 | -4.7645 | -7.1577E-02 | 2.5892E-02 | -7.7141E-03 | 1.3259E-03 | -1.1852E-04 | 3.7385E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.16 | mm | 0.0973 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.5 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.55 | mm | 0.0524 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.97 | mm | 0.0158 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
