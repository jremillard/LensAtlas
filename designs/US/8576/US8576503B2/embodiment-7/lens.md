# Miniature camera lens, 4 elements, 3.44 mm, f/2.9

- lens: US8576503B2/embodiment-7
- source: US8576503B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.44
- f_number: 2.9
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.44 mm at f/2.9, with a
half field of 31.8 degrees.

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
- Half field: 31.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3006 | 0.531 | 1.535 / 56.3 | element 1, asphere |
| 2 | 80.3213 | 0.05 | air | asphere |
| 3 | infinity | 0.101 | air | stop |
| 4 | -5.8432 | 0.622 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.7105 | 0.486 | air | asphere |
| 6 | -1.26317 | 0.377 | 1.543 / 56.5 | element 3, asphere |
| 7 | -3.1459 | 0.06 | air | asphere |
| 8 | 0.9527 | 0.981 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.54938 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.426925 | 5.55745E-02 | 9.39548E-02 | 1.61305E-02 | -7.99044E-03 | -5.46487E-06 | 0 |
| 2 | 47.0317 | 1.213E-01 | -2.87574E-01 | 4.56422E-01 | -4.70604E-01 | -3.90501E-06 | 0 |
| 4 | -1 | 2.86512E-02 | -4.74592E-01 | 1.20302E+00 | -2.75465E+00 | -3.72229E-06 | 0 |
| 5 | 19.3452 | 1.20609E-01 | -5.15074E-01 | 1.00134E+00 | -1.25219E+00 | 5.55177E-01 | 0 |
| 6 | -20 | -1.19805E-01 | -1.99081E-01 | 2.44442E-01 | 5.7021E-03 | -3.2358E-01 | 0 |
| 7 | 5.45672 | -4.35941E-01 | 4.90531E-01 | -3.12017E-01 | 7.97899E-02 | 3.36807E-02 | 0 |
| 8 | -7.86042 | -2.22047E-01 | 1.36854E-01 | -3.65796E-02 | 3.92287E-03 | 1.67532E-04 | -5.55869E-05 |
| 9 | -1.76361 | -1.88592E-01 | 8.31198E-02 | -2.74184E-02 | 5.24711E-03 | -4.35283E-04 | 6.44836E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.47 | mm | 0.0198 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.18 | mm | 0.0334 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
