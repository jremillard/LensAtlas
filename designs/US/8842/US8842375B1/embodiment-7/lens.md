# Miniature camera lens, 5 elements, 3.97 mm, f/2.7

- lens: US8842375B1/embodiment-7
- source: US8842375B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97
- f_number: 2.7
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.97 mm at f/2.7, with a half field of
38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.681 | 0.501 | 1.542 / 62.9 | element 1, asphere |
| 2 | 3.898 | 0.078 | air | asphere |
| 3 | infinity | 0.302 | air | stop |
| 4 | 2.605 | 0.259 | 1.633 / 23.4 | element 2, asphere |
| 5 | 1.84 | 0.178 | air | asphere |
| 6 | 38.57 | 0.689 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.781 | 0.211 | air | asphere |
| 8 | -1.17 | 0.379 | 1.633 / 23.4 | element 4, asphere |
| 9 | -1.831 | 0.221 | air | asphere |
| 10 | 2.615 | 1.154 | 1.557 / 47.2 | element 5, asphere |
| 11 | 1.709 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.8958 | 8.4356E-02 | -8.7622E-03 | 2.5356E-02 | -3.0543E-02 | 3.1742E-02 | -1.2613E-02 | 0 |
| 2 | -1.6885 | -1.5224E-02 | -1.3907E-02 | 6.6727E-02 | -1.0538E-01 | 6.183E-02 | -1.3464E-02 | 0 |
| 4 | -19.307 | -6.225E-02 | -1.5185E-01 | -2.2909E-02 | 1.5683E-01 | -1.288E-01 | 2.979E-02 | 0 |
| 5 | 1.1552 | -1.6464E-01 | 2.6756E-02 | -1.5208E-01 | 2.5512E-01 | -2.0456E-01 | 5.7738E-02 | 0 |
| 6 | -27.867 | 8.5593E-03 | 2.3014E-02 | 6.2864E-02 | -7.0769E-02 | 1.4303E-02 | 2.1935E-03 | 0 |
| 7 | -9.0431 | -1.3126E-01 | -6.578E-02 | 2.4233E-01 | -1.1646E-01 | 1.4027E-02 | 7.2282E-04 | 0 |
| 8 | -4.0623 | 2.0475E-03 | -4.2719E-01 | 8.7547E-01 | -6.6036E-01 | 2.3117E-01 | -3.1882E-02 | 0 |
| 9 | -10.058 | -2.7665E-01 | 2.1638E-01 | -8.4047E-02 | 4.2282E-02 | -1.5135E-02 | 1.9392E-03 | 0 |
| 10 | -10.49 | -2.9369E-01 | 1.8978E-01 | -8.7351E-02 | 2.5971E-02 | -3.8344E-03 | 1.7788E-04 | 5.7734E-06 |
| 11 | -0.62232 | -1.7793E-01 | 7.0988E-02 | -2.3457E-02 | 5.1351E-03 | -7.1498E-04 | 5.6592E-05 | -1.9635E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0159 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.05 | mm | 0.0404 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.4 | mm | 0.0912 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.59 | mm | 0.0527 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.26 | mm | 0.13 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
