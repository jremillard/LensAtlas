# Miniature camera lens, 5 elements, 3.28 mm, f/2.45

- lens: US8736977B2/embodiment-9
- source: US8736977B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: 2.45
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.28 mm at f/2.45, with a
half field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.209 | air | stop |
| 2 | 1.14525 | 0.479 | 1.544 / 55.9 | element 1, asphere |
| 3 | -29.6972 | 0.103 | air | asphere |
| 4 | -2.79364 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | -100 | 0.36 | air | asphere |
| 6 | -11.1002 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | -100 | 0.246 | air | asphere |
| 8 | -1.82054 | 0.546 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.73739 | 0.283 | air | asphere |
| 10 | -3.5833 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.22613 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.93396 | 4.75955E-01 | -5.52734E-01 | 5.31029E-01 | 1.34921E-01 | -5.19251E-01 | -3.31404E-01 |
| 3 | -50 | -1.13858E-02 | 1.47162E-01 | -6.30653E-01 | 1.64125E+00 | -3.04364E+00 | 2.22908E+00 |
| 4 | -42.0146 | 9.59709E-04 | 3.02862E-01 | 4.02951E-01 | -4.07372E+00 | 7.91997E+00 | -4.23425E+00 |
| 5 | -50 | 2.10949E-01 | -3.99521E-02 | 5.57245E-01 | -2.42337E+00 | 2.84703E+00 | 5.61982E-01 |
| 6 | -1 | -4.33739E-01 | -4.52642E-01 | 1.09098E+00 | -1.57296E+00 | 3.66405E-01 | 0 |
| 7 | -37.0633 | -3.41635E-01 | -1.62801E-01 | 4.22017E-01 | -2.58095E-01 | 3.13407E-01 | 0 |
| 8 | 1.84974 | 2.74821E-02 | 2.06607E-01 | -7.8783E-01 | 1.50946E+00 | -1.11427E+00 | 2.86243E-01 |
| 9 | -3.49507 | -2.05826E-01 | 3.92158E-01 | -4.30751E-01 | 3.24794E-01 | -1.19169E-01 | 1.0328E-02 |
| 10 | -71.7395 | -4.80816E-02 | -5.07367E-02 | 4.13341E-02 | -5.09328E-03 | -1.739E-03 | 3.67782E-04 |
| 11 | -11.1823 | -1.07449E-01 | 4.0047E-02 | -1.93749E-02 | 6.94534E-03 | -1.55669E-03 | 1.63571E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.04 | mm | 0.0163 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.5 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.54 | mm | 0.156 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.93 | mm | 0.0154 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.65 | mm | 0.0132 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
