# Miniature camera lens, 5 elements, 3.31 mm, f/1.92

- lens: US10185128B2/embodiment-8
- source: US10185128B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.31
- f_number: 1.92
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.31 mm at f/1.92, with a half field of 41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.674 | 0.61 | 1.545 / 56 | element 1, asphere |
| 3 | -18.857 | 0.035 | air | asphere |
| 4 | 37.403 | 0.21 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.709 | 0.39 | air | asphere |
| 6 | infinity | 0.21 | 1.671 / 19.3 | element 3, asphere |
| 7 | 6.131 | 0.191 | air | asphere |
| 8 | -3.754 | 0.954 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.764 | 0.052 | air | asphere |
| 10 | 5.087 | 0.499 | 1.515 / 56.5 | element 5, asphere |
| 11 | 0.739 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.739 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.1493 | 1.2507E-01 | -4.634E-02 | -3.294E-01 | 7.2723E-01 | -8.8029E-01 | 3.8928E-01 | 0 |
| 3 | 9.6813 | -2.7323E-01 | 7.3411E-01 | -1.3939E+00 | 1.2689E+00 | -4.5865E-01 | 2.1931E-02 | 0 |
| 4 | 90 | -2.3016E-01 | 1.1029E+00 | -2.0484E+00 | 2.2587E+00 | -1.1521E+00 | 2.8872E-01 | 0 |
| 5 | -11.912 | -4.9295E-02 | 3.3666E-01 | -3.7749E-01 | -1.3838E-01 | 5.6934E-01 | -2.9431E-01 | 0 |
| 6 | 0 | -5.0335E-01 | 9.6785E-02 | -2.3602E-01 | 2.8013E-01 | -7.8069E-01 | 5.2171E-01 | 0 |
| 7 | -22.054 | -3.5474E-01 | 2.7322E-02 | 5.0307E-02 | 2.1805E-01 | -3.4668E-01 | 1.9379E-01 | -1.2742E-02 |
| 8 | -31.417 | -3.9556E-02 | -1.8499E-02 | -6.4326E-01 | 1.7885E+00 | -1.8697E+00 | 9.0427E-01 | -1.7155E-01 |
| 9 | -3.4377 | -1.2936E-01 | -1.0129E-01 | 3.1903E-01 | -4.3718E-01 | 3.3443E-01 | -1.2108E-01 | 1.6188E-02 |
| 10 | -1 | -1.8374E-01 | -2.2147E-02 | 1.0309E-01 | -6.7368E-02 | 2.1654E-02 | -3.5101E-03 | 2.2728E-04 |
| 11 | -4.9567 | -1.1981E-01 | 5.77E-02 | -2.1178E-02 | 5.0884E-03 | -7.7804E-04 | 6.6329E-05 | -2.3584E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.31 | mm | 0.0132 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.52 | mm | 0.0682 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.14 | mm | 0.0731 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.59 | mm | 0.0127 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.75 | mm | 0.014 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
