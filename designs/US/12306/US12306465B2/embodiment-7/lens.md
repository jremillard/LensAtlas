# Miniature camera lens, 5 elements, 6.26 mm, f/1.29

- lens: US12306465B2/embodiment-7
- source: US12306465B2
- example: Embodiment 7, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 1.29
- half_field_deg: 26.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
head-mounted device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.26 mm at
f/1.29, with a half field of 26.4 degrees.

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
- Half field: 26.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.06 | air | stop |
| 2 | 5.301 | 2.3 | 1.544 / 56 | element 1, asphere |
| 3 | -9.3053 | 0.667 | air | asphere |
| 4 | -5.6068 | 1 | 1.686 / 18.4 | element 2, asphere |
| 5 | 4.8222 | 0.304 | air | asphere |
| 6 | 3.5862 | 2.018 | 1.614 / 26 | element 3, asphere |
| 7 | -5.6318 | 0.12 | air | asphere |
| 8 | 4.3968 | 1 | 1.66 / 20.4 | element 4, asphere |
| 9 | -16.7045 | 0.176 | air | asphere |
| 10 | -6.9429 | 0.5 | 1.669 / 19.5 | element 5, asphere |
| 11 | 3.8485 | 1.668 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.161374 | -2.18564E-03 | 1.9254E-04 | -2.16876E-04 | 3.77802E-05 | -3.52234E-06 | 0 | 0 |
| 3 | -23.7685 | -2.25021E-03 | -1.2611E-03 | 5.84861E-05 | 5.44534E-06 | -6.40235E-07 | 0 | 0 |
| 4 | 0.845288 | 2.22072E-03 | -1.69965E-03 | 2.3423E-04 | -2.85784E-06 | -1.72473E-07 | -9.87414E-09 | 0 |
| 5 | -10.0089 | -6.46422E-03 | -3.39688E-04 | 1.77887E-05 | 1.83601E-06 | 1.31664E-07 | -8.87949E-09 | 0 |
| 6 | -1.34954 | -7.44145E-03 | 7.04829E-04 | -1.04192E-04 | -3.19019E-06 | 4.50742E-07 | 1.47948E-08 | 0 |
| 7 | 0.303018 | 4.06662E-03 | -5.30715E-05 | -2.17525E-05 | 6.91647E-07 | 2.34415E-08 | 6.97852E-09 | 0 |
| 8 | -12.2416 | 8.53814E-03 | -2.72643E-03 | -1.38094E-05 | 1.52897E-05 | 1.26152E-06 | -1.16087E-07 | 0 |
| 9 | 7.30657 | 4.9088E-04 | -8.48201E-05 | -5.23069E-05 | 2.57468E-06 | 7.68682E-07 | -3.80773E-08 | 0 |
| 10 | 4.16272 | 4.50115E-03 | 6.64432E-04 | 5.04082E-05 | -2.59199E-06 | -5.23748E-07 | -1.79023E-08 | 4.8326E-09 |
| 11 | -6.62515 | 6.03839E-03 | -1.39423E-03 | 1.11477E-04 | 7.17519E-06 | -1.92828E-06 | 7.98211E-08 | -6.89073E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.57 | mm | 0.0526 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.64 | mm | 0.0291 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.89 | mm | 0.0311 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.38 | mm | 0.043 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
