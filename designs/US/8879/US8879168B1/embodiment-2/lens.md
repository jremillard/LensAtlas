# Miniature camera lens, 4 elements, 1.51 mm, f/2.12

- lens: US8879168B1/embodiment-2
- source: US8879168B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.51
- f_number: 2.12
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.51 mm at f/2.12, with a half field of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.028 | air | stop |
| 2 | -86.606 | 0.436 | 1.544 / 55.9 | element 1, asphere |
| 3 | -0.633 | 0.071 | air | asphere |
| 4 | -4.836 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.681 | 0.159 | air | asphere |
| 6 | -1.02 | 0.6 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.463 | 0.05 | air | asphere |
| 8 | 0.777 | 0.23 | 1.614 / 25.6 | element 4, asphere |
| 9 | 0.393 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.221 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -50 | -4.3604E-01 | -5.9937E+00 | 3.4911E+01 | -1.5257E+02 | 0 | 0 | 0 |
| 3 | -6.9298 | -2.1551E+00 | 4.707E+00 | -1.2381E+01 | 6.2575E+00 | 0 | 0 | 0 |
| 4 | -50 | -1.6947E-01 | -7.6697E+00 | 3.393E+01 | -7.95E+01 | 8.7499E+01 | 0 | 0 |
| 5 | 1.1548 | -7.1585E-01 | -7.3869E-01 | 2.2634E+00 | -1.7362E+00 | 0 | 0 | 0 |
| 6 | -4.0113 | 2.1754E-01 | -1.05E+00 | 6.5452E+00 | -1.1172E+01 | 7.8088E+00 | -1.8631E+00 | -1.6943E-01 |
| 7 | -1.5741 | 1.9784E-01 | -6.8326E-01 | -3.9918E+00 | 1.7017E+01 | -1.8247E+01 | 6.0668E+00 | 0 |
| 8 | -16.288 | 2.1845E-01 | -2.8538E+00 | 6.7936E+00 | -7.6381E+00 | 3.2857E+00 | 3.035E-03 | -2.0974E-01 |
| 9 | -4.5667 | -2.6492E-01 | -6.7027E-01 | 2.5267E+00 | -3.6515E+00 | 2.6224E+00 | -8.9191E-01 | 1.099E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.51 | mm | 0.00604 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.17 | mm | 0.00936 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.94 | mm | 0.0155 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.16 | mm | 0.00928 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.68 | mm | 0.0134 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
