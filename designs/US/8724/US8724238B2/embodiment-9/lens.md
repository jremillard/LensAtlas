# Miniature camera lens, 5 elements, 3.4 mm, f/2.8

- lens: US8724238B2/embodiment-9
- source: US8724238B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 2.8
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Monofocal optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.4 mm at f/2.8, with a
half field of 31.9 degrees.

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
- Half field: 31.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.06 | air | stop |
| 2 | 2.414 | 0.705 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.203 | 0.249 | air | asphere |
| 4 | -0.861 | 0.35 | 1.64 / 23.3 | element 2, asphere |
| 5 | -3.033 | 0.188 | air | asphere |
| 6 | -38.029 | 0.284 | 1.64 / 23.3 | element 3, asphere |
| 7 | -2.135 | 0.344 | air | asphere |
| 8 | -1.948 | 0.25 | 1.535 / 56.3 | element 4, asphere |
| 9 | -2.335 | 0.35 | air | asphere |
| 10 | -1.853 | 0.28 | 1.535 / 56.3 | element 5, asphere |
| 11 | -28.571 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.8652 | -1.5064E-01 | -1.488E-01 | -5.7989E-01 | -6.7705E-01 | -4.6832E-01 | 0 | 0 |
| 3 | -1 | -1.9159E-01 | -2.1965E-01 | 5.0795E-01 | -7.3277E-01 | 2.097E-02 | 0 | 0 |
| 4 | -2.3975 | 6.9327E-03 | 4.5723E-01 | -1.0035E-01 | -7.3462E-02 | 3.4088E-02 | 0 | 0 |
| 5 | -4.0755 | -1.5547E-02 | 2.3051E-01 | -2.031E-01 | 1.031E-01 | -1.0543E-01 | 0 | 0 |
| 6 | -1 | -2.1365E-01 | -2.3127E-01 | -2.1856E-01 | 3.0824E-01 | -9.473E-02 | 7.1897E-02 | 1.6716E-02 |
| 7 | -20 | -5.7592E-02 | -2.5E-01 | -1.7346E-02 | 1.7893E-02 | 2.6986E-01 | 0 | 0 |
| 8 | -1.3916 | 1.9311E-01 | -3.9007E-01 | 8.3446E-02 | -7.7148E-02 | 1.0334E-01 | 0 | 0 |
| 9 | 0.39631 | 8.0093E-02 | -3.2415E-02 | -2.6954E-03 | -7.7952E-03 | 4.6374E-03 | 0 | 0 |
| 10 | -0.72195 | -6.0488E-02 | 7.7455E-02 | -7.1064E-03 | -1.3031E-02 | -2.2614E-03 | 0 | 0 |
| 11 | -1 | -2.8715E-02 | -2.576E-02 | 1.266E-02 | -2.9308E-03 | -2.1531E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.59 | mm | 0.0127 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.01 | mm | 0.0161 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.53 | mm | 0.0282 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -28.38 | mm | 0.227 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.72 | mm | 0.0298 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
