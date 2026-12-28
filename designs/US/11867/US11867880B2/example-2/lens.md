# Miniature camera lens, 7 elements, 6.2 mm, f/1.86

- lens: US11867880B2/example-2
- source: US11867880B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 1.86
- half_field_deg: 43.93
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 6.2 mm at f/1.86, with a half field
of 43.93 degrees.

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
- Half field: 43.93 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7202 | air | stop in the patent, stop |
| 2 | 2.2644 | 0.9974 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 7.919 | 0.1029 | air | 2 in the patent, asphere |
| 4 | 16.6771 | 0.3 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 6.8115 | 0.3366 | air | 4 in the patent, asphere |
| 6 | 31.8409 | 0.3 | 1.68 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 30.9217 | 0.1666 | air | 6 in the patent, asphere |
| 8 | 36.7407 | 0.4118 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 51.95 | 0.5017 | air | 8 in the patent, asphere |
| 10 | 16.521 | 0.51 | 1.57 / 37.3 | 9 in the patent, element 5, asphere |
| 11 | 23.6966 | 0.5463 | air | 10 in the patent, asphere |
| 12 | 4.1831 | 0.6194 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 24.4914 | 0.9604 | air | 12 in the patent, asphere |
| 14 | -2.4263 | 0.55 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | 25.0455 | 0.1827 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.51 / 64.2 | 15 in the patent |
| 17 | infinity | 0.3842 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0713 | 8.2006E-04 | -2.0738E-05 | 1.9672E-03 | -4.253E-03 | 4.8377E-03 | -3.2568E-03 | 1.275E-03 |
| 3 | -40.2214 | -1.5644E-02 | 1.0582E-02 | -7.0086E-03 | 6.2476E-03 | -4.3483E-03 | 1.4499E-03 | -1.0619E-04 |
| 4 | 6.7515 | -2.4857E-02 | 1.2683E-02 | 3.6654E-02 | -7.5837E-02 | 7.8766E-02 | -4.9779E-02 | 1.9118E-02 |
| 5 | 4.1265 | -9.0544E-03 | 3.3768E-02 | -4.4317E-02 | 7.3611E-02 | -8.7428E-02 | 6.4838E-02 | -2.8717E-02 |
| 6 | 91.8371 | -2.8057E-02 | 3.1932E-02 | -8.3535E-02 | 1.5035E-01 | -1.8166E-01 | 1.407E-01 | -6.7115E-02 |
| 7 | 83.6107 | -2.9457E-02 | 2.1365E-02 | -1.117E-02 | -1.619E-02 | 3.7709E-02 | -3.3681E-02 | 1.5974E-02 |
| 8 | 57.7377 | -4.1723E-02 | 1.1249E-02 | 3.9976E-03 | -1.7412E-02 | 1.2957E-02 | -1.9333E-03 | -2.3809E-03 |
| 9 | -22.8091 | -4.154E-02 | 2.0595E-02 | -2.9013E-02 | 2.8862E-02 | -2.0619E-02 | 9.2395E-03 | -2.3962E-03 |
| 10 | 12.6813 | -4.4464E-02 | 1.8688E-02 | -2.622E-02 | 2.9995E-02 | -2.3015E-02 | 1.0685E-02 | -2.9237E-03 |
| 11 | 18.1611 | -5.2786E-02 | 1.1465E-02 | -4.0799E-03 | 2.6787E-03 | -1.5117E-03 | 4.91E-04 | -8.5227E-05 |
| 12 | 0 | -1.7424E-02 | -9.8455E-03 | 2.2951E-03 | -2.8369E-04 | 3.7258E-05 | -4.4971E-06 | 3.3894E-07 |
| 13 | 18.5482 | 2.2559E-02 | -1.8026E-02 | 3.8497E-03 | -3.5599E-04 | 3.9063E-06 | 2.265E-06 | -2.166E-07 |
| 14 | -4.0471 | -1.7698E-02 | -5.5431E-04 | 1.4313E-03 | -2.9108E-04 | 2.964E-05 | -1.7819E-06 | 6.4324E-08 |
| 15 | 22.8276 | -1.5074E-02 | 2.8283E-04 | 5.271E-04 | -1.2183E-04 | 1.3088E-05 | -8.0006E-07 | 2.8736E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.7125E-04 | 2.3701E-05 |
| 3 | -5.3389E-05 | 1.0053E-05 |
| 4 | -4.0755E-03 | 3.7102E-04 |
| 5 | 7.0237E-03 | -7.2852E-04 |
| 6 | 1.8006E-02 | -2.0856E-03 |
| 7 | -3.8753E-03 | 3.7877E-04 |
| 8 | 1.2881E-03 | -1.8904E-04 |
| 9 | 3.0193E-04 | -9.9421E-06 |
| 10 | 4.3153E-04 | -2.621E-05 |
| 11 | 7.4507E-06 | -2.5915E-07 |
| 12 | -1.3407E-08 | 2.1464E-10 |
| 13 | 8.4984E-09 | -1.2712E-10 |
| 14 | -1.295E-09 | 1.1206E-11 |
| 15 | -5.6727E-10 | 4.7558E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.47 | mm | 0.0438 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.2 | mm | 0.138 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1820.86 | mm | 14.6 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 227.69 | mm | 1.82 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 93.24 | mm | 0.746 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.14 | mm | 0.0731 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.09 | mm | 0.0327 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.93 deg | 6.12 | mm | 0.122 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element1` (calculated 5.42617): index printed to two decimals (1.55; about
  1.546 gives 5.47).
- **Doubtful value** `ih` (calculated 6.25806): the printed height may be that of the image sensor,
  or a rounded field angle.
