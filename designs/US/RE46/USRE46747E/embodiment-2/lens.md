# Miniature camera lens, 5 elements, 2.85 mm, f/2.45

- lens: USRE46747E/embodiment-2
- source: USRE46747E
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 2.45
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.85 mm at f/2.45, with a half field of
38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.183 | air | stop |
| 2 | 0.99517 | 0.384 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.0012 | 0.053 | air | asphere |
| 4 | 4.463 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.41091 | 0.219 | air | asphere |
| 6 | -5.5779 | 0.308 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.00163 | 0.148 | air | asphere |
| 8 | -1.72324 | 0.269 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.89103 | 0.474 | air | asphere |
| 10 | 1.44143 | 0.413 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.74077 | 0.4 | air | asphere |
| 12 | infinity | 0.1 | 1.516 / 64.1 |  |
| 13 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0688502 | 2.5892E-02 | 2.2223E-02 | 6.60918E-02 | 6.19733E-01 | -9.41374E-01 | 8.55178E-02 | 0 |
| 3 | -30 | -3.13122E-01 | 4.83341E-01 | -5.98899E-01 | 1.79077E+00 | -2.68994E-01 | -1.22676E-01 | 0 |
| 4 | 3 | -5.79512E-01 | 9.15215E-01 | -6.28339E-03 | -4.3844E-01 | 7.57127E-02 | 7.84947E-02 | 0 |
| 5 | -16.0883 | -2.97877E-02 | 1.03649E+00 | -1.1136E+00 | 2.05247E+00 | -3.71567E-02 | 8.06883E-01 | 0 |
| 6 | 2.43205 | -2.49204E-01 | 2.78333E-01 | 7.77147E-01 | -2.23445E-01 | -1.59406E+00 | 2.80195E+00 | -1.818E+00 |
| 7 | -2.28263 | -7.02749E-02 | -2.40392E-01 | 6.28421E-01 | 4.12552E-01 | -5.30755E-01 | -1.96983E-02 | 0 |
| 8 | -18.8163 | 1.08745E-01 | -7.85078E-01 | 1.16013E+00 | -1.10042E+00 | 2.36807E-01 | 4.2067E-01 | -6.20491E-01 |
| 9 | 0.284586 | 3.18903E-01 | -4.20075E-01 | 1.06162E-01 | 2.1632E-01 | -1.16204E-01 | -1.40508E-01 | 9.50575E-02 |
| 10 | -30 | -2.94009E-01 | 1.17479E-01 | -5.13621E-02 | 1.18668E-02 | 4.58634E-03 | -8.02211E-04 | -2.82421E-04 |
| 11 | -7.45249 | -1.27522E-01 | 4.66619E-02 | -1.82663E-02 | 3.99323E-03 | -1.25535E-03 | 2.35232E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.44 | mm | 0.0675 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.57 | mm | 0.0446 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -81.09 | mm | 0.649 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.53 | mm | 0.0282 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
