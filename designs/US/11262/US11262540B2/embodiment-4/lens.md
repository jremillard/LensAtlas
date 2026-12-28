# Miniature camera lens, 8 elements, 5.11 mm, f/1.57

- lens: US11262540B2/embodiment-4
- source: US11262540B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.11
- f_number: 1.57
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal length
is 5.11 mm at f/1.57, with a half field of 24.2 degrees.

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
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.02 | 0.914 | 1.545 / 56.1 | element 1, asphere |
| 2 | 4.71 | 0.537 | air | asphere |
| 3 | infinity | -0.309 | air | stop |
| 4 | 3.01 | 0.441 | 1.545 / 56.1 | element 2, asphere |
| 5 | 13.493 | 0.033 | air | asphere |
| 6 | 4.232 | 0.17 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.79 | 0.224 | air | asphere |
| 8 | 5.971 | 0.288 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.575 | 0.498 | air | asphere |
| 10 | 5.17 | 0.233 | 1.634 / 23.8 | element 5, asphere |
| 11 | 10.052 | 0.213 | air | asphere |
| 12 | 248.862 | 0.394 | 1.672 / 18.8 | element 6, asphere |
| 13 | 70.673 | 0.358 | air | asphere |
| 14 | 1.376 | 0.332 | 1.544 / 55.9 | element 7, asphere |
| 15 | 1.319 | 0.439 | air | asphere |
| 16 | -3.198 | 0.493 | 1.688 / 18.7 | element 8, asphere |
| 17 | -42.623 | 0.2 | air | asphere |
| 18 | infinity | 0.11 | 1.517 / 64.2 |  |
| 19 | infinity | 0.093 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.34968 | 1.1721E-03 | 7.3647E-04 | 1.0042E-03 | -1.1053E-03 | 4.0452E-04 | -4.9171E-05 | 0 |
| 2 | -2.0956 | -1.2972E-03 | -4.1381E-03 | 2.1185E-03 | -3.213E-04 | 0 | 0 | 0 |
| 4 | 0.50721 | 5.4549E-03 | -1.1228E-02 | 1.1629E-02 | -3.4987E-03 | 0 | 0 | 0 |
| 5 | -88.11 | -3.5948E-02 | 1.2482E-01 | -1.3875E-01 | 7.6075E-02 | -2.163E-02 | 2.5688E-03 | 0 |
| 6 | -13.202 | -1.2265E-01 | 3.137E-01 | -3.957E-01 | 2.6774E-01 | -9.2147E-02 | 1.2722E-02 | 0 |
| 7 | -7.1241 | -4.7252E-02 | 2.1096E-01 | -2.686E-01 | 1.8015E-01 | -3.7392E-02 | -1.4644E-03 | 0 |
| 8 | -8.2316 | -4.0957E-02 | 1.2456E-01 | -2.2457E-01 | 2.3105E-01 | -1.1076E-01 | 2.1589E-02 | 0 |
| 9 | 1.5801 | -4.9406E-02 | 8.3163E-03 | -2.017E-02 | -1.2852E-02 | 4.5849E-02 | -3.9534E-02 | 1.0442E-02 |
| 10 | 1.554 | -6.413E-02 | -2.2198E-01 | 5.8295E-01 | -9.5006E-01 | 8.3052E-01 | -3.7594E-01 | 6.8047E-02 |
| 11 | -65.852 | -8.4105E-02 | -5.2042E-02 | 1.7177E-01 | -1.9332E-01 | 1.0183E-01 | -1.9452E-02 | -2.4035E-05 |
| 12 | -90 | -9.7195E-02 | 1.7255E-01 | -9.5845E-02 | 2.6121E-02 | -3.174E-03 | 5.2188E-05 | 0 |
| 13 | -81.932 | -1.8836E-01 | 3.0782E-01 | -2.5004E-01 | 1.2825E-01 | -4.0188E-02 | 6.9832E-03 | -5.2202E-04 |
| 14 | -5.2821 | -2.3302E-01 | 1.6306E-01 | -1.4779E-01 | 1.003E-01 | -3.9799E-02 | 8.3399E-03 | -7.1097E-04 |
| 15 | -1.7111 | -3.1245E-01 | 2.841E-01 | -2.2614E-01 | 1.2843E-01 | -4.8245E-02 | 1.1107E-02 | -1.4261E-03 |
| 16 | -45.299 | -3.7587E-01 | 6.821E-01 | -6.3365E-01 | 3.6597E-01 | -1.3717E-01 | 3.3029E-02 | -4.8998E-03 |
| 17 | 70.253 | -4.82E-01 | 7.044E-01 | -5.7091E-01 | 2.9805E-01 | -1.0387E-01 | 2.411E-02 | -3.5971E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |
| 15 | 7.9558E-05 | 0 |
| 16 | 4.0727E-04 | -1.4552E-05 |
| 17 | 3.1337E-04 | -1.2129E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11 | mm | 0.0204 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.01 | mm | 0.0561 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.86 | mm | 0.103 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.33 | mm | 0.0586 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.48 | mm | 0.132 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -147.01 | mm | 1.18 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 55.58 | mm | 0.445 | printed | TABLE-US-00009 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.05 | mm | 0.0404 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.2 deg | 2.39 | mm | 0.0478 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
