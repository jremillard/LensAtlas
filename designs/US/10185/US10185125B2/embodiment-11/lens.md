# Miniature camera lens, 5 elements, 3.1 mm, f/2

- lens: US10185125B2/embodiment-11
- source: US10185125B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.1
- f_number: 2
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.1 mm at f/2, with a half field of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.5 | 0.634 | 1.545 / 56.1 | element 1, asphere |
| 3 | 3.561 | 0.131 | air | asphere |
| 4 | 6.044 | 0.433 | 1.545 / 56.1 | element 2, asphere |
| 5 | -3.006 | 0.057 | air | asphere |
| 6 | -3.35 | 0.277 | 1.671 / 19.3 | element 3, asphere |
| 7 | 20.133 | -0.043 | air | asphere |
| 8 | infinity | 0.282 | air |  |
| 9 | -100.728 | 0.732 | 1.671 / 19.3 | element 4, asphere |
| 10 | -1.514 | 0.209 | air | asphere |
| 11 | 10.789 | 0.329 | 1.65 / 21.5 | element 5, asphere |
| 12 | 0.975 | 0.6 | air | asphere |
| 13 | infinity | 0.145 | 1.517 / 64.2 |  |
| 14 | infinity | 0.169 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.627 | -1.1278E-01 | 1.094E-01 | -8.5704E-01 | 1.6367E+00 | -1.7919E+00 | 5.6622E-01 | 0 |
| 3 | -2.8496 | -1.2226E-01 | -2.5454E-01 | 7.9442E-02 | -4.2789E-01 | 7.391E-01 | 0 | 0 |
| 4 | -0.000004985 | -1.5592E-01 | -3.8212E-01 | 6.9917E-01 | -3.1224E+00 | 6.2153E+00 | -3.5433E+00 | 0 |
| 5 | 1.3038 | -7.6682E-01 | 2.5487E+00 | -5.0747E+00 | 4.8374E+00 | -1.8313E+00 | 0 | 0 |
| 6 | 12.09 | -1.0242E+00 | 4.049E+00 | -8.4335E+00 | 1.0424E+01 | -8.5557E+00 | 3.6499E+00 | 0 |
| 7 | -36.637 | -5.2542E-01 | 1.3223E+00 | -2.0652E+00 | 1.808E+00 | -1.2168E+00 | 4.6682E-01 | 0 |
| 9 | -59.003 | -9.2271E-02 | -1.8533E-01 | -1.3845E-01 | 1.2442E+00 | -2.7756E+00 | 2.732E+00 | -1.3054E+00 |
| 10 | -5.5101 | 8.5484E-02 | -6.9916E-01 | 1.2157E+00 | -1.5057E+00 | 1.3402E+00 | -7.4017E-01 | 1.7625E-01 |
| 11 | -68.081 | -5.5127E-01 | 7.6653E-02 | -2.5579E-01 | 1.0503E+00 | -1.1922E+00 | 5.6476E-01 | -9.6746E-02 |
| 12 | -5.8795 | -3.3875E-01 | 2.5677E-01 | -1.2188E-01 | 3.6024E-02 | -6.3679E-03 | 5.8239E-04 | -1.7861E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.29 | mm | 0.0343 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.75 | mm | 0.03 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.29 | mm | 0.0183 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.67 | mm | 0.0134 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
