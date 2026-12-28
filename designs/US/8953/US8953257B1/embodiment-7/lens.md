# Miniature camera lens, 5 elements, 3.65 mm, f/2.3

- lens: US8953257B1/embodiment-7
- source: US8953257B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.65
- f_number: 2.3
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system
and image capturing device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.65 mm
at f/2.3, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.072 | air | stop |
| 2 | 2.143 | 0.896 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.023 | 0.388 | air | asphere |
| 4 | -1.733 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | -20.328 | 0.05 | air | asphere |
| 6 | 11.79 | 0.425 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.074 | 0.161 | air | asphere |
| 8 | -0.773 | 0.3 | 1.65 / 21.4 | element 4, asphere |
| 9 | -0.923 | 0.05 | air | asphere |
| 10 | 1.888 | 0.98 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.378 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.3996 | 9.7147E-02 | -1.2759E-01 | 1.2436E-01 | -2.6461E-01 | 3.591E-01 | -2.58E-01 | 0 |
| 3 | -1 | -1.3946E-01 | 1.948E-02 | -1.4808E-01 | 1.2578E-01 | -2.142E-02 | -2.2782E-02 | 0 |
| 4 | -0.011644 | -2.9747E-01 | 3.3028E-01 | -2.9853E-01 | 2.1324E-01 | -9.0155E-02 | 1.5174E-02 | 0 |
| 5 | 20 | -3.406E-01 | 5.1854E-01 | -6.6846E-01 | 6.0434E-01 | -3.7549E-01 | 1.048E-01 | 0 |
| 6 | -90 | -1.6735E-01 | -6.1962E-02 | 8.9029E-02 | -8.523E-02 | 4.3622E-02 | 0 | 0 |
| 7 | -32.118 | -8.6707E-02 | -1.2013E-01 | 5.9827E-02 | 4.8157E-02 | -2.9134E-02 | 0 | 0 |
| 8 | -7.5436 | -2.1205E-01 | 6.3296E-01 | -8.4079E-01 | 5.0262E-01 | -9.1994E-02 | -2.035E-02 | 0 |
| 9 | -8.4031 | -5.5309E-01 | 1.2639E+00 | -1.4663E+00 | 9.2382E-01 | -3.0095E-01 | 4.1207E-02 | 0 |
| 10 | -0.74427 | -4.7474E-01 | 6.9006E-01 | -8.3411E-01 | 6.0346E-01 | -2.582E-01 | 6.1017E-02 | -6.0998E-03 |
| 11 | -9.3362 | -2.8891E-02 | -5.2235E-03 | 4.929E-04 | 5.2612E-04 | -1.9337E-04 | 2.4437E-05 | -1.0158E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.93 | mm | 0.0234 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.28 | mm | 0.0262 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -34.01 | mm | 0.272 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -28.79 | mm | 0.23 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -34.4979): weak meniscus; the printed rounded radii
  give -34.50, within their rounding of -34.01.
