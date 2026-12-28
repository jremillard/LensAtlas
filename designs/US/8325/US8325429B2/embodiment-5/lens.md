# Miniature camera lens, 5 elements, 3.91 mm, f/2.5

- lens: US8325429B2/embodiment-5
- source: US8325429B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 2.5
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.91 mm at f/2.5, with a
half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.144 | air | stop |
| 2 | 1.61336 | 0.775 | 1.544 / 55.9 | element 1, asphere |
| 3 | -15.7548 | 0.05 | air | asphere |
| 4 | 9.7248 | 0.251 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.36802 | 0.463 | air | asphere |
| 6 | 12.4072 | 0.265 | 1.634 / 23.8 | element 3, asphere |
| 7 | 7.3678 | 0.217 | air | asphere |
| 8 | -4.1291 | 0.943 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.86241 | 0.269 | air | asphere |
| 10 | -3.7297 | 0.368 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.25413 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.387 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.98559 | 2.00182E-01 | -1.92603E-01 | 1.56684E-01 | -4.50091E-02 | -5.93417E-02 | -1.73795E-02 |
| 3 | -1 | -6.34975E-02 | 1.3528E-02 | -1.71711E-01 | 2.85303E-01 | -3.51336E-01 | 1.05986E-01 |
| 4 | 10 | -6.53333E-02 | 2.46611E-02 | 1.43004E-01 | -6.32506E-01 | 8.36609E-01 | -4.62123E-01 |
| 5 | 3.12806 | -4.10735E-02 | 5.65293E-02 | 8.45788E-02 | -3.25802E-01 | 4.02487E-01 | -1.81497E-01 |
| 6 | -1 | -1.54043E-01 | -1.29711E-01 | 2.5386E-01 | -2.23143E-01 | 8.58048E-02 | 0 |
| 7 | -1 | -1.18735E-01 | -8.84036E-02 | 1.14246E-01 | -4.87758E-02 | 1.19387E-02 | 0 |
| 8 | 7.13435 | -2.10786E-02 | 6.56824E-02 | -1.71177E-01 | 1.98528E-01 | -9.55876E-02 | 1.70628E-02 |
| 9 | -3.51534 | -1.17673E-01 | 1.13641E-01 | -8.84323E-02 | 4.35725E-02 | -9.71443E-03 | 6.63722E-04 |
| 10 | -29.9889 | -9.93844E-03 | -2.26513E-02 | 8.47034E-03 | -5.43249E-04 | -1.13709E-04 | 1.29413E-05 |
| 11 | -9.93534 | -4.34597E-02 | 1.0593E-02 | -4.19451E-03 | 9.79058E-04 | -1.26542E-04 | 6.99146E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -29.21 | mm | 0.234 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.82 | mm | 0.0146 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.68 | mm | 0.0134 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
