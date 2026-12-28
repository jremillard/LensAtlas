# Miniature camera lens, 4 elements, 8.495 mm, f/1.6

- lens: US10120168B2/embodiment-6
- source: US10120168B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.495
- f_number: 1.6
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 8.495 mm at
f/1.6, with a half field of 25 degrees.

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
- Half field: 25.0003 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.731 | air | stop |
| 2 | 4.27309488 | 1.304 | 1.544 / 55.96 | element 1, asphere |
| 3 | 11.22649337 | 1.247 | air | asphere |
| 4 | 4.654528236 | 1.134 | 1.643 / 22.47 | element 2, asphere |
| 5 | 3.046150003 | 1.113 | air | asphere |
| 6 | 8.42670726 | 0.678 | 1.544 / 55.96 | element 3, asphere |
| 7 | -15.47796534 | 1.455 | air | asphere |
| 8 | 3.925934621 | 1.263 | 1.535 / 56.27 | element 4, asphere |
| 9 | 2.81157911 | 0.507 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.13 |  |
| 11 | infinity | 1.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -7.608576 | 9.904536E-03 | -1.447232E-03 | 1.558677E-04 | -1.1015E-05 |
| 3 | 0 | -7.248815E-03 | 4.211247E-04 | -3.509205E-05 | -7.469654E-07 |
| 4 | 0 | -1.924839E-02 | -1.970297E-04 | 1.786034E-04 | -5.73378E-06 |
| 5 | 0 | -2.392397E-02 | 1.362234E-04 | 5.878563E-05 | -4.926238E-06 |
| 6 | 0 | -3.173824E-03 | 8.549678E-04 | -1.421639E-04 | 2.410112E-06 |
| 7 | 0 | -9.353319E-03 | 2.825378E-03 | -2.600144E-04 | 8.833695E-06 |
| 8 | 0 | -2.875847E-02 | 1.503355E-03 | 3.860194E-06 | -2.647852E-06 |
| 9 | -4.200297 | -1.070909E-02 | 4.359306E-04 | -1.334552E-06 | -3.556393E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.49483 | mm | 0.034 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.856 | mm | 0.0948 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.833 | mm | 0.151 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.098 | mm | 0.0808 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -30.561 | mm | 0.244 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
