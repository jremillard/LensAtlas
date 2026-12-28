# Telephoto lens, 5 elements, 11.91 mm, f/2.55

- lens: US12181730B2/embodiment-6
- source: US12181730B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.91
- f_number: 2.55
- half_field_deg: 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 11.91 mm at f/2.55, with a half field of 10.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.1727 | 1.658 | 1.545 / 56.1 | element 1, asphere |
| 2 | -5.0507 | 0.061 | air | asphere |
| 3 | -13.9574 | 0.599 | 1.566 / 37.4 | element 2, asphere |
| 4 | 2.2864 | 0.54 | air | asphere |
| 5 | infinity | -0.019 | air | stop |
| 6 | 26.7816 | 0.717 | 1.534 / 56 | element 3, asphere |
| 7 | -5.8499 | 1.83 | air | asphere |
| 8 | 11.5215 | 0.371 | 1.686 / 18.4 | element 4, asphere |
| 9 | 11.388 | 0.091 | air | asphere |
| 10 | infinity | -0.061 | air |  |
| 11 | 1.7893 | 0.334 | 1.587 / 28.3 | element 5, asphere |
| 12 | 1.6088 | 1.68 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 4.485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.282964 | -1.24762E-03 | -1.07747E-05 | 2.73037E-05 | -1.4782E-05 | 0 | 0 | 0 |
| 2 | 0 | 1.05959E-02 | 3.18904E-04 | -4.96513E-04 | 6.1794E-05 | -2.07453E-06 | 0 | 0 |
| 3 | 21.9778 | -3.40465E-02 | 1.21132E-02 | -2.31822E-03 | 2.96249E-04 | -2.57401E-05 | 1.2461E-06 | 0 |
| 4 | -0.709377 | -3.89721E-02 | 4.23708E-03 | -1.38304E-03 | 6.30298E-04 | -9.86577E-05 | 3.53038E-06 | 0 |
| 6 | 0 | 3.36137E-02 | -7.98139E-03 | -1.08397E-03 | 4.40145E-04 | 3.46861E-05 | -1.00945E-05 | 0 |
| 7 | -1.96229 | 1.63811E-02 | 2.72507E-04 | -1.10061E-03 | -1.0172E-04 | 1.16701E-04 | -1.12494E-05 | 0 |
| 8 | -17.7868 | 3.5638E-02 | -3.4793E-02 | 1.93941E-02 | -9.85966E-03 | 2.47565E-03 | -1.20691E-04 | -3.2604E-05 |
| 9 | 37.4083 | -6.72356E-03 | -1.43087E-02 | 1.49777E-02 | -1.30727E-02 | 5.44822E-03 | -1.02344E-03 | 6.28661E-05 |
| 11 | -0.209922 | -1.25097E-01 | 1.18355E-02 | 1.58508E-02 | -1.09936E-02 | 2.82514E-03 | -2.24189E-04 | -2.0444E-05 |
| 12 | -1.01112 | -8.04085E-02 | -4.9546E-03 | 2.82013E-02 | -1.63713E-02 | 4.28259E-03 | -4.50455E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.91 | mm | 0.0476 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.43 | mm | 0.0274 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.06 | mm | 0.0725 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10950.48 | mm | 87.6 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -86.12 | mm | 0.689 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
