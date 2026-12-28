# Miniature camera lens, 5 elements, 3.17 mm, f/1.86

- lens: US10185125B2/embodiment-5
- source: US10185125B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.17
- f_number: 1.86
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.17 mm at f/1.86, with a half field of 44.9 degrees.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.483 | 0.46 | 1.545 / 56.1 | element 1, asphere |
| 2 | 3.764 | 0.096 | air | asphere |
| 3 | infinity | 0.274 | air | stop |
| 4 | -11.588 | 0.397 | 1.544 / 56 | element 2, asphere |
| 5 | -2.465 | -0.24 | air | asphere |
| 6 | infinity | 0.27 | air |  |
| 7 | -9.905 | 0.293 | 1.66 / 20.4 | element 3, asphere |
| 8 | 5.917 | 0.365 | air | asphere |
| 9 | -2.276 | 0.791 | 1.584 / 28.2 | element 4, asphere |
| 10 | -0.764 | 0.03 | air | asphere |
| 11 | 6.386 | 0.584 | 1.639 / 23.3 | element 5, asphere |
| 12 | 0.864 | 0.7 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.77244 | -5.1489E-02 | 1.2149E-01 | -3.8733E-01 | 4.8395E-01 | -3.1269E-01 | 5.8382E-03 | 0 |
| 2 | -0.47933 | 9.8867E-03 | -1.5305E-01 | 4.8228E-01 | -1.0802E+00 | 9.0862E-01 | -2.7325E-01 | 0 |
| 4 | 46.478 | -2.5116E-02 | -2.4175E-01 | 7.5496E-01 | -2.3321E+00 | 3.1531E+00 | -1.764E+00 | 0 |
| 5 | 0.35419 | -4.7686E-01 | 1.6967E+00 | -4.2305E+00 | 4.9062E+00 | -2.2998E+00 | 3.0602E-02 | 0 |
| 7 | 49.338 | -7.0693E-01 | 1.7088E+00 | -3.5443E+00 | 3.1405E+00 | -4.3953E-01 | -7.073E-01 | 0 |
| 8 | -23.563 | -3.1629E-01 | 4.2728E-01 | -6.6815E-01 | 6.5772E-01 | -4.1018E-01 | 1.2728E-01 | 0 |
| 9 | -3.1097 | -1.026E-01 | 8.1848E-02 | -6.4602E-01 | 1.3694E+00 | -1.3783E+00 | 6.9435E-01 | -1.3623E-01 |
| 10 | -3.3128 | -1.7622E-01 | 1.6808E-02 | 7.9877E-02 | -1.845E-01 | 1.9612E-01 | -8.5297E-02 | 1.2992E-02 |
| 11 | -90 | -7.376E-02 | -8.8799E-02 | 1.4125E-01 | -8.1786E-02 | 2.3735E-02 | -3.432E-03 | 1.9722E-04 |
| 12 | -6.0053 | -9.0485E-02 | 3.6498E-02 | -1.0792E-02 | 2.3434E-03 | -3.9193E-04 | 4.0349E-05 | -1.7282E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.17 | mm | 0.0127 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.19 | mm | 0.0335 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.67 | mm | 0.0454 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.57 | mm | 0.0446 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.63 | mm | 0.013 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
