# Miniature camera lens, 5 elements, 1.58 mm, f/2.22

- lens: US8908288B2/embodiment-5
- source: US8908288B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.58
- f_number: 2.22
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 1.58 mm at f/2.22, with a
half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.657 | 0.305 | 1.634 / 23.8 | element 1, asphere |
| 2 | 1.826 | 0.169 | air | asphere |
| 3 | infinity | -0.014 | air | stop |
| 4 | 2.888 | 0.369 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.246 | 0.081 | air | asphere |
| 6 | -2.35 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 4.534 | 0.071 | air | asphere |
| 8 | -2.473 | 0.522 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.509 | 0.03 | air | asphere |
| 10 | 0.944 | 0.334 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.452 | 0.3 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.36291 | 3.7017E-01 | 4.6951E-01 | -3.0455E+00 | 1.3208E+01 | -1.8504E+01 | 0 | 0 |
| 2 | -4.6181 | 1.2741E+00 | -3.8138E+00 | 3.8161E+01 | -1.1864E+02 | 4.0189E+00 | 0 | 0 |
| 4 | -11.144 | 2.9495E-01 | -1.8373E+00 | 1.2404E+01 | -1.4936E+02 | 0 | 0 | 0 |
| 5 | -15.447 | -1.7894E+00 | 1.3354E-02 | -7.0453E+00 | -8.3306E-01 | 0 | 0 | 0 |
| 6 | -45.854 | -3.1722E+00 | 4.4804E+00 | -3.6627E+01 | 1.992E+02 | -2.4787E+02 | 0 | 0 |
| 7 | -77.711 | -1.0036E+00 | 2.2964E+00 | -4.3515E+00 | 0 | 0 | 0 | 0 |
| 8 | 12.977 | 5.9064E-01 | -2.7316E+00 | 1.5623E+01 | -5.4635E+01 | 1.0813E+02 | -1.2243E+02 | 6.1883E+01 |
| 9 | -1.7868 | -4.1718E-01 | -2.2298E-01 | 2.569E+00 | -4.6955E+00 | 4.7456E+00 | 1.5991E+01 | -2.3784E+01 |
| 10 | -2.0138 | -1.4541E+00 | 2.5811E+00 | -3.6644E+00 | 3.6599E+00 | -2.2811E+00 | 8.3262E-01 | -1.4041E-01 |
| 11 | -3.3898 | -8.1809E-01 | 1.4514E+00 | -2.0519E+00 | 1.8839E+00 | -1.0285E+00 | 2.9749E-01 | -3.4701E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.58 | mm | 0.00632 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16.62 | mm | 0.133 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.38 | mm | 0.019 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.41 | mm | 0.0193 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.08 | mm | 0.00864 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
