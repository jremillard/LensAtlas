# Miniature camera lens, 7 elements, 3.678 mm, f/1.9

- lens: US10620402B2/embodiment-6
- source: US10620402B2
- example: Embodiment 6, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.678
- f_number: 1.9
- half_field_deg: 37.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.678 mm at f/1.9, with a half field of
37.99 degrees.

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
- Half field: 37.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop in the patent, stop |
| 2 | 2.102 | 0.421 | 1.713 / 53.8 | 1 in the patent, element 1, asphere |
| 3 | 5.863 | 0.032 | air | 2 in the patent, asphere |
| 4 | 2.681 | 0.255 | 1.661 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.093 | 0.44 | air | 4 in the patent, asphere |
| 6 | -7.341 | 0.241 | 1.64 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | -5.882 | 0.036 | air | 6 in the patent, asphere |
| 8 | -22.267 | 0.86 | 1.545 / 54.6 | 7 in the patent, element 4, asphere |
| 9 | -15.904 | 0.024 | air | 8 in the patent, asphere |
| 10 | -13.994 | 0.253 | 1.64 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 4.707 | 0.138 | air | 10 in the patent, asphere |
| 12 | 1.775 | 0.58 | 1.713 / 53.8 | 11 in the patent, element 6, asphere |
| 13 | 14.592 | 0.91 | air | 12 in the patent, asphere |
| 14 | -0.690216289 | 0.123 | 1.535 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | -0.843773684 | 0.217 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.713 / 53.83 | 15 in the patent |
| 17 | infinity | 0.386 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.24127 | -7.0391E-03 | 1.3202E-01 | -5.0804E-01 | 1.2661E+00 | -1.9569E+00 | 1.9198E+00 | -1.1417E+00 |
| 3 | -248.95 | -7.2941E-02 | 3.3545E-01 | -9.3877E-01 | 2.4994E+00 | -4.938E+00 | 6.4627E+00 | -5.2732E+00 |
| 4 | -49.64 | -7.7612E-02 | 3.7972E-01 | -1.6114E+00 | 5.7361E+00 | -1.385E+01 | 2.1334E+01 | -2.0179E+01 |
| 5 | 2.1487 | -1.4364E-01 | 5.1962E-02 | -7.58E-02 | 2.829E-01 | -8.6873E-01 | 1.0885E+00 | -5.7476E-01 |
| 6 | 0 | -1.3738E-01 | -6.3807E-02 | 4.2788E-03 | 1.0433E-01 | -2.928E-01 | 2.4155E-01 | 3.8964E-02 |
| 7 | -17.236 | -5.6558E-02 | -2.4005E-01 | 5.1647E-01 | -1.4139E+00 | 3.2646E+00 | -4.772E+00 | 4.1487E+00 |
| 8 | -150.59 | 3.839E-02 | -9.8078E-02 | 4.1522E-02 | -4.6001E-03 | 1.4672E-02 | -6.7456E-03 | 0 |
| 9 | 91.176 | -1.8505E-01 | 3.0019E-02 | -8.0949E-03 | 1.0009E-02 | -4.2424E-03 | 9.4174E-04 | 0 |
| 10 | 0 | -1.9368E-01 | 6.3509E-02 | -3.1064E-04 | 3.2291E-03 | -1.621E-03 | -3.3987E-04 | 0 |
| 11 | -652.46 | -1.3311E-01 | 8.7392E-02 | -7.5301E-02 | 8.5097E-02 | -5.7381E-02 | 1.994E-02 | -2.7717E-03 |
| 12 | -21.16 | 1.2829E-01 | -3.1882E-01 | 4.1403E-01 | -3.5525E-01 | 1.8351E-01 | -5.4523E-02 | 8.1336E-03 |
| 13 | 0 | -1.5735E-02 | 5.4354E-03 | -1.691E-02 | 6.3516E-03 | -5.1515E-04 | -2.2963E-04 | 5.5654E-05 |
| 14 | -3.1557 | -2.0212E-01 | 1.373E-01 | -4.5257E-02 | 8.2529E-03 | -6.4405E-04 | 4.2603E-05 | -1.6207E-05 |
| 15 | -8.2144 | -1.4669E-01 | 1.5183E-01 | -8.1072E-02 | 2.6625E-02 | -5.5714E-03 | 6.9471E-04 | -4.3507E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.6508E-01 | -4.3485E-02 |
| 3 | 2.4463E+00 | -4.9217E-01 |
| 4 | 1.0679E+01 | -2.4166E+00 |
| 5 | -2.9648E-02 | 1.089E-01 |
| 6 | -1.0243E-01 | 4.2205E-02 |
| 7 | -1.9024E+00 | 3.5036E-01 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -1.7619E-04 | 6.8036E-05 |
| 12 | -4.1443E-04 | -5.5621E-07 |
| 13 | -1.964E-06 | -2.1508E-07 |
| 14 | -1.5932E-06 | 7.0481E-07 |
| 15 | 6.564E-07 | 2.2598E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.678 | mm | 0.0147 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.376 | mm | 0.035 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.312 | mm | 0.138 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.133 | mm | 0.345 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 97.161 | mm | 0.777 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.436 | mm | 0.0435 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.773 | mm | 0.0222 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.814 | mm | 0.0785 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.995 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
