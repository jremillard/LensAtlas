# Miniature camera lens, 6 elements, 3.6 mm, f/2.2

- lens: US8743483B2/embodiment-2
- source: US8743483B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.2
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.6 mm at f/2.2, with a half field of
38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.937 | 0.25 | 1.607 / 26.6 | element 1, asphere |
| 2 | 1.262 | 0.238 | air | asphere |
| 3 | infinity | -0.188 | air | stop |
| 4 | 1.389 | 0.698 | 1.544 / 55.9 | element 2, asphere |
| 5 | -8.846 | 0.55 | air | asphere |
| 6 | -2.057 | 0.3 | 1.64 / 23.3 | element 3, asphere |
| 7 | -3.844 | 0.204 | air | asphere |
| 8 | 1.984 | 0.271 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.151 | 0.208 | air | asphere |
| 10 | 23.736 | 0.371 | 1.535 / 56.3 | element 5, asphere |
| 11 | -2.156 | 0.167 | air | asphere |
| 12 | 2.061 | 0.473 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.875 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.321 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.066 | -5.3171E-02 | -6.5256E-03 | 4.0191E-02 | -8.9933E-02 | 8.2224E-02 | -2.8374E-02 | 0 |
| 2 | -0.81143 | -1.6728E-01 | 1.5025E-02 | 1.2033E-01 | -2.275E-01 | 2.7828E-01 | -1.3384E-01 | 0 |
| 4 | -1.7911 | -2.5913E-02 | 3.309E-03 | 3.1288E-02 | -2.0533E-02 | 1.9706E-03 | 0 | 0 |
| 5 | 9.995 | -5.8301E-02 | -7.6982E-04 | -7.1996E-02 | 8.8314E-02 | -4.7551E-02 | 0 | 0 |
| 6 | 2.9045 | -7.7717E-02 | -3.7749E-03 | -1.4182E-01 | 6.5556E-01 | -5.3494E-01 | 1.5634E-01 | 0 |
| 7 | -3.75 | -1.0074E-01 | -1.5352E-01 | 2.4931E-01 | -7.3794E-02 | 1.3068E-02 | -2.0858E-03 | 0 |
| 8 | -1.5186 | -1.2556E-02 | -1.706E-01 | 1.23E-01 | -1.5607E-02 | -1.6678E-02 | 4.9765E-03 | 0 |
| 9 | -12.106 | 1.7642E-01 | -3.5191E-01 | 1.8648E-01 | 4.078E-03 | -4.0723E-02 | 1.4364E-02 | -1.5513E-03 |
| 10 | -9.2399 | 3.203E-01 | -3.3568E-01 | 1.303E-01 | -1.4472E-02 | -7.371E-03 | 2.8586E-03 | -2.8412E-04 |
| 11 | -1.2086 | 4.3213E-01 | -2.6958E-01 | 7.8765E-02 | -8.2648E-03 | -1.0707E-03 | 3.1101E-04 | -1.7711E-05 |
| 12 | -10.49 | -1.8639E-01 | 5.65E-02 | 1.8882E-02 | -1.4735E-02 | 3.4317E-03 | -3.5273E-04 | 1.3389E-05 |
| 13 | -4.1873 | -1.5788E-01 | 9.4529E-02 | -4.0574E-02 | 1.1009E-02 | -1.8334E-03 | 1.7431E-04 | -7.2562E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.93 | mm | 0.0554 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.4 | mm | 0.0592 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 29.91 | mm | 0.239 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
