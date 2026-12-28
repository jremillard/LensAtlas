# Miniature camera lens, 5 elements, 3.38 mm, f/2.4

- lens: US8908288B2/embodiment-11
- source: US8908288B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 2.4
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.38 mm at f/2.4, with a
half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.044 | air | stop |
| 2 | 2.829 | 0.526 | 1.542 / 62.9 | element 1, asphere |
| 3 | 18.115 | 0.17 | air | asphere |
| 4 | 8.059 | 0.518 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.486 | 0.183 | air | asphere |
| 6 | -2.732 | 0.3 | 1.633 / 23.4 | element 3, asphere |
| 7 | 43.06 | 0.236 | air | asphere |
| 8 | -8.964 | 1.008 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.782 | 0.071 | air | asphere |
| 10 | 4.343 | 0.483 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.678 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.5898 | -2.8347E-02 | -5.1628E-03 | -1.0862E-01 | 7.8393E-02 | -8.7563E-02 | 0 |
| 3 | -10.581 | -1.4419E-01 | -1.5033E-01 | 6.6869E-02 | -1.1747E-01 | 3.3716E-02 | 0 |
| 4 | -2.8083 | -1.3584E-01 | -1.5135E-01 | -7.7117E-02 | -8.4388E-02 | 6.1352E-03 | 0 |
| 5 | -13.692 | -4.8495E-02 | -1.6861E-01 | -1.1191E-03 | 1.836E-02 | -8.4816E-03 | 0 |
| 6 | -5.8195 | -1.0091E-01 | -4.3362E-02 | -9.627E-03 | 6.1859E-02 | -2.0663E-02 | 0 |
| 7 | 15 | -6.9301E-02 | 1.8098E-03 | 7.4869E-03 | 3.9952E-03 | -2.242E-03 | 0 |
| 8 | -9.2801 | -1.4512E-02 | -3.3456E-02 | -4.2048E-02 | 2.432E-02 | 4.3883E-04 | 0 |
| 9 | -3.679 | -8.9191E-02 | 1.9854E-03 | -9.9394E-04 | -2.2996E-03 | -9.2784E-05 | 1.0438E-03 |
| 10 | -11.792 | -8.9723E-02 | -5.0317E-02 | 3.4577E-02 | -2.806E-03 | -1.9269E-03 | 2.6607E-04 |
| 11 | -4.2076 | -7.6135E-02 | 1.9191E-02 | -3.2994E-03 | 4.0525E-04 | -5.124E-05 | 3.4562E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.1 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.37 | mm | 0.043 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.05 | mm | 0.0324 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.51 | mm | 0.0121 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.59 | mm | 0.0127 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
