# Miniature camera lens, 5 elements, 4.65 mm, f/2.95

- lens: US8649112B2/embodiment-5
- source: US8649112B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.95
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 4.65 mm at f/2.95, with a half field of 30
degrees.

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
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4181 | 0.571 | 1.544 / 55.9 | element 1, asphere |
| 2 | -83.3333 | 0.017 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 2.71028 | 0.34 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.33961 | 0.577 | air | asphere |
| 6 | -5.6564 | 0.331 | 1.64 / 23.3 | element 3, asphere |
| 7 | -10.1289 | 0.12 | air | asphere |
| 8 | -1.14854 | 0.346 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.31711 | 0.05 | air | asphere |
| 10 | 10.3088 | 1.4 | 1.544 / 55.9 | element 5, asphere |
| 11 | -93.633 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.702 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.30524 | 2.59181E-01 | -2.76088E-01 | 2.89808E-01 | -2.52498E-01 | 8.53859E-02 | -1.74991E-02 |
| 2 | -10 | -1.54415E-02 | 1.93672E-02 | -1.20546E-01 | 1.1152E-01 | 3.96427E-02 | -1.28206E-01 |
| 4 | -1.24363 | -2.52658E-02 | 1.13655E-01 | -5.38196E-02 | -8.49315E-02 | 3.94072E-01 | -2.56665E-01 |
| 5 | -1.42346 | 4.54109E-02 | 9.13649E-02 | 1.29658E-01 | -1.15068E-01 | 2.94559E-01 | 1.12872E-01 |
| 6 | 13.1823 | -2.19522E-01 | -1.96037E-01 | 1.95241E-01 | -2.03118E-01 | -3.86302E-01 | 0 |
| 7 | 29.2271 | -1.47324E-01 | -5.49952E-02 | 7.72542E-02 | -7.75731E-02 | 3.5346E-02 | 0 |
| 8 | -0.300433 | 2.44852E-01 | 9.89886E-02 | -2.39637E-01 | 2.89934E-01 | -1.66718E-01 | 3.73374E-02 |
| 9 | -4.11429 | -3.85084E-02 | 1.56813E-01 | -1.18658E-01 | 6.10142E-02 | -2.03578E-02 | 2.75896E-03 |
| 10 | -0.500653 | -3.64181E-02 | -1.00684E-02 | 9.08931E-03 | -1.02833E-03 | -2.09304E-04 | 3.04936E-05 |
| 11 | -1 | -4.97326E-02 | 1.18334E-02 | -5.17876E-03 | 1.28709E-03 | -1.92752E-04 | 1.27413E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.57 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.58 | mm | 0.0366 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.62 | mm | 0.165 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -70.43 | mm | 0.563 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.15 | mm | 0.137 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
