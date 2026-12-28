# Miniature camera lens, 5 elements, 3.46 mm, f/2.4

- lens: US8964308B2/embodiment-4
- source: US8964308B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.46
- f_number: 2.4
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.46 mm at f/2.4, with a
half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.131 | 0.435 | 1.544 / 55.9 | element 1, asphere |
| 2 | -4.05 | -0.067 | air | asphere |
| 3 | infinity | 0.296 | air | stop |
| 4 | 4.406 | 0.254 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.952 | 0.211 | air | asphere |
| 6 | 13.075 | 0.599 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.823 | 0.406 | air | asphere |
| 8 | -0.633 | 0.288 | 1.633 / 23.4 | element 4, asphere |
| 9 | -0.964 | 0.076 | air | asphere |
| 10 | 1.646 | 1.177 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.534 | 0.5 | air | asphere |
| 12 | infinity | 0.18 | 1.517 / 64.2 |  |
| 13 | infinity | 0.494 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -30 | 1.542E-03 | -5.7925E-02 | -1.4345E-02 | -8.3512E-02 | 1.5159E-01 | -1.2078E-01 | 0 |
| 2 | -1 | -3.4122E-02 | -6.7764E-02 | 8.5359E-02 | -2.8137E-01 | 3.4926E-01 | -1.7695E-01 | 0 |
| 4 | -28.609 | -9.1422E-02 | -1.2279E-01 | 1.138E-01 | 8.5734E-02 | -4.3376E-01 | 2.4326E-01 | 0 |
| 5 | 1.6525 | -2.349E-01 | 1.4059E-01 | -4.2767E-01 | 5.8599E-01 | -4.9352E-01 | 1.5163E-01 | 0 |
| 6 | -30 | -1.5187E-02 | 1.4679E-02 | 9.2641E-02 | -8.2279E-02 | 2.1675E-02 | 1.1947E-03 | 0 |
| 7 | -3.76 | -2.2489E-02 | -1.9257E-01 | 3.3819E-01 | -1.3593E-01 | 1.505E-02 | -6.3429E-04 | 0 |
| 8 | -3.3698 | 9.8059E-02 | -9.8523E-01 | 1.973E+00 | -1.6158E+00 | 6.2442E-01 | -9.7833E-02 | 0 |
| 9 | -6.2148 | -2.227E-01 | -4.1119E-02 | 3.2252E-01 | -1.9292E-01 | 4.5836E-02 | -4.2097E-03 | 0 |
| 10 | -2.1619 | -4.3219E-01 | 2.7235E-01 | -9.1262E-02 | -8.0333E-03 | 1.7727E-02 | -4.9193E-03 | 4.2567E-04 |
| 11 | -0.63091 | -2.2773E-01 | 1.0787E-01 | -4.4056E-02 | 1.2123E-02 | -2.1565E-03 | 2.1981E-04 | -9.8844E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.46 | mm | 0.0138 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.83 | mm | 0.0306 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.76 | mm | 0.0461 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.41 | mm | 0.0353 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.81 | mm | 0.126 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
