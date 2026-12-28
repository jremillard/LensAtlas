# Camera lens, 4 elements, 11.43 mm, f/3.1

- lens: US10139594B2/embodiment-3
- source: US10139594B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.43
- f_number: 3.1
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 11.43 mm at f/3.1, with a half field of 14.1 degrees.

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
- Half field: 14.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.346 | air | stop |
| 2 | 4.167 | 2 | 1.545 / 56 | element 1, asphere |
| 3 | -9.655 | 0.074 | air | asphere |
| 4 | -12.241 | 2.5 | 1.639 / 23.5 | element 2, asphere |
| 5 | 16.719 | 1.438 | air | asphere |
| 6 | 15.978 | 1.132 | 1.639 / 23.5 | element 3, asphere |
| 7 | 15.143 | 0.201 | air | asphere |
| 8 | -2.507 | 0.438 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.817 | 1.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 2.051 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.050562 | -3.9118E-03 | 7.9392E-04 | -1.8563E-03 | 1.2773E-03 | -5.042E-04 | 1.0066E-04 | -8.0525E-06 |
| 3 | 0.45312 | 1.2709E-03 | -3.1221E-03 | 4.6942E-04 | -2.0595E-04 | 7.6956E-05 | -8.9898E-06 | 0 |
| 4 | -4.8023 | 7.9279E-03 | -2.0429E-03 | 4.0149E-04 | -2.2402E-04 | 9.382E-05 | -1.1378E-05 | 0 |
| 5 | -49.483 | 2.9258E-03 | 8.7172E-04 | 2.9654E-06 | -8.3816E-05 | 2.6653E-05 | 0 | 0 |
| 6 | 34.267 | -4.1184E-02 | -9.8692E-04 | -4.3264E-03 | 2.7767E-03 | -8.0304E-04 | 9.9759E-05 | 0 |
| 7 | -39.937 | -5.3526E-02 | 1.8193E-02 | -6.1437E-03 | 1.1931E-03 | -1.043E-04 | 3.3327E-06 | 0 |
| 8 | -0.56607 | 3.217E-02 | 4.5673E-02 | -3.2558E-02 | 1.0819E-02 | -2.0364E-03 | 2.0844E-04 | -8.955E-06 |
| 9 | -0.66774 | 4.3171E-02 | 2.1565E-02 | -1.7575E-02 | 5.5776E-03 | -9.7258E-04 | 8.9675E-05 | -3.3269E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.43 | mm | 0.0457 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.71 | mm | 0.0857 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -961.58 | mm | 7.69 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.23 | mm | 0.122 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
