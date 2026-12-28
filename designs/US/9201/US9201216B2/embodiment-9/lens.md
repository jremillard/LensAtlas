# Miniature camera lens, 6 elements, 3.06 mm, f/2.3

- lens: US9201216B2/embodiment-9
- source: US9201216B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.06
- f_number: 2.3
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.06 mm at f/2.3, with a half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop |
| 2 | 3.139 | 0.24 | 1.65 / 21.4 | element 1, asphere |
| 3 | 2.436 | 0.114 | air | asphere |
| 4 | 1.271 | 0.384 | 1.53 / 55.8 | element 2, asphere |
| 5 | 1.567 | 0.123 | air | asphere |
| 6 | 2.308 | 0.667 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.069 | 0.202 | air | asphere |
| 8 | -1.266 | 0.4 | 1.65 / 21.4 | element 4, asphere |
| 9 | -2.824 | 0.183 | air | asphere |
| 10 | -11.571 | 0.336 | 1.544 / 55.9 | element 5, asphere |
| 11 | -5.165 | 0.046 | air | asphere |
| 12 | 1.353 | 0.893 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.198 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -48.065 | 7.0153E-02 | -8.2562E-03 | -4.3612E-01 | 8.5472E-01 | -5.8773E-01 | 0 | 0 |
| 3 | 0.90894 | -3.7741E-01 | 9.6928E-01 | -2.2098E+00 | 2.6147E+00 | -1.2616E+00 | 0 | 0 |
| 4 | 0.035877 | -4.1871E-01 | 8.4618E-01 | -1.6252E+00 | 1.7756E+00 | -1.105E+00 | 2.7489E-01 | 0 |
| 5 | 0.90263 | -2.6107E-01 | 1.1096E-01 | 2.1091E-01 | -7.6661E-01 | 6.4258E-01 | -2.186E-01 | 0 |
| 6 | 2.3933 | -1.4488E-01 | -4.6178E-02 | 1.3007E-01 | -3.5857E-02 | -2.1688E-01 | 1.1916E-01 | 0 |
| 7 | -9.9998 | -7.1397E-02 | -7.7573E-02 | 1.2838E-01 | -1.311E-01 | -9.5546E-03 | 3.8788E-02 | 0 |
| 8 | -2.1754 | -7.4036E-02 | 5.1894E-02 | 3.8089E-01 | -8.4732E-01 | 6.1184E-01 | -1.4223E-01 | 0 |
| 9 | -6.9654 | -1.5896E-01 | 2.9655E-01 | -2.4334E-01 | 1.1172E-01 | -3.2955E-02 | 7.6813E-03 | 0 |
| 10 | 2.9283 | 3.128E-01 | -2.9545E-01 | 1.4464E-01 | -3.5169E-02 | -6.3347E-03 | 3.3718E-03 | 0 |
| 11 | -6.5975 | 3.7231E-01 | -3.898E-01 | 2.9985E-01 | -1.7164E-01 | 6.0813E-02 | -1.1469E-02 | 8.7537E-04 |
| 12 | -2.1816 | -1.5105E-01 | 2.0192E-02 | 1.4701E-02 | -1.0079E-02 | 2.668E-03 | -1.2767E-04 | -3.8629E-05 |
| 13 | -1.4122 | -1.9639E-01 | 1.0473E-01 | -4.4293E-02 | 1.2888E-02 | -2.3993E-03 | 2.5391E-04 | -1.153E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06 | mm | 0.0122 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.34 | mm | 0.155 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.77 | mm | 0.0702 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.93 | mm | 0.0314 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.83 | mm | 0.135 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 19.32 | mm | 0.155 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
