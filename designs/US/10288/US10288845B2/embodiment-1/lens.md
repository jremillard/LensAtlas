# Camera lens, 5 elements, 12.03 mm, f/2.79

- lens: US10288845B2/embodiment-1
- source: US10288845B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.03
- f_number: 2.79
- half_field_deg: 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 12.03 mm at f/2.79, with a half field of 12.3 degrees.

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
- Half field: 12.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.145 | 2.553 | 1.545 / 56 | element 1, asphere |
| 2 | -13.409 | 0.134 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | -5.393 | 0.448 | 1.639 / 23.3 | element 2, asphere |
| 5 | 12.808 | 0.147 | air | asphere |
| 6 | 5.082 | 0.454 | 1.559 / 40.4 | element 3, asphere |
| 7 | 4.864 | 0.56 | air | asphere |
| 8 | 88.327 | 0.372 | 1.544 / 56 | element 4, asphere |
| 9 | 4.195 | 0.47 | air | asphere |
| 10 | 2.982 | 0.59 | 1.66 / 20.4 | element 5, asphere |
| 11 | 5.262 | 0.54 | air | asphere |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 4.173 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.22868 | -2.3687E-03 | 1.2639E-03 | -7.8415E-04 | 2.305E-04 | -4.1059E-05 | 3.2818E-06 | -7.5225E-08 |
| 2 | 22.567 | -4.8794E-02 | 1.0426E-01 | -8.4589E-02 | 3.5185E-02 | -8.1172E-03 | 9.962E-04 | -5.0888E-05 |
| 4 | -43.815 | -2.3554E-02 | 1.1208E-01 | -8.5019E-02 | 2.3751E-02 | -2.0131E-04 | -1.0584E-03 | 1.4247E-04 |
| 5 | 33.851 | 1.4902E-01 | -3.8572E-01 | 7.592E-01 | -7.6405E-01 | 4.0631E-01 | -1.0981E-01 | 1.1993E-02 |
| 6 | 8.9544 | 8.3662E-02 | -4.3855E-01 | 9.5576E-01 | -1.0255E+00 | 5.7964E-01 | -1.6583E-01 | 1.8996E-02 |
| 7 | 10.482 | -5.599E-02 | 6.1596E-02 | 1.6461E-01 | -3.9802E-01 | 3.2123E-01 | -1.1418E-01 | 1.4904E-02 |
| 8 | 29.228 | -2.5096E-01 | 7.1623E-01 | -9.6343E-01 | 6.8611E-01 | -2.6654E-01 | 5.1208E-02 | -3.7311E-03 |
| 9 | -99.179 | -1.8969E-01 | 6.3994E-01 | -9.6064E-01 | 7.9393E-01 | -3.76E-01 | 9.4939E-02 | -9.8979E-03 |
| 10 | -16.759 | -6.6425E-02 | 1.8163E-01 | -2.4073E-01 | 1.8265E-01 | -7.8697E-02 | 1.7844E-02 | -1.6516E-03 |
| 11 | -1.718 | -6.6757E-02 | 1.0093E-01 | -1.2331E-01 | 9.3326E-02 | -4.0402E-02 | 9.1874E-03 | -8.5075E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.03 | mm | 0.0481 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.95 | mm | 0.0396 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.88 | mm | 0.047 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -796.17 | mm | 6.37 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.11 | mm | 0.0649 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.45 | mm | 0.0756 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
