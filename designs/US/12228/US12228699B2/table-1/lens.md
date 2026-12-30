# Telephoto lens, 7 elements, 30.9 mm, f/4.35

- lens: US12228699B2/table-1
- source: US12228699B2
- example: Table 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: 4.35
- half_field_deg: 5.825
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 10 aspheric surfaces. The focal length is 30.9 mm at f/4.35, with a half field of
5.825 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 4.35 (focal length divided by entrance pupil diameter).
- Half field: 5.825 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.5 | 1.723 / 29.5 | element 1 |
| 2 | infinity | 5.5 | 1.723 / 29.5 | element 2 |
| 3 | infinity | 3 | air |  |
| 4 | 8.74 | 1.548 | 1.534 / 55.7 | element 3, asphere |
| 5 | -31.09 | 0.213 | air | asphere |
| 6 | 140.84 | 0.8 | 1.615 / 26.0 | element 4, asphere |
| 7 | 11.25 | 9.35 | air | asphere |
| 8 | 7.26 | 1.098 | 1.671 / 19.2 | element 5, asphere |
| 9 | 19.87 | 0.3 | air | asphere |
| 10 | 32.05 | 1.181 | 1.615 / 26.0 | element 6, asphere |
| 11 | 4.39 | 0.249 | air | asphere |
| 12 | 7.27 | 0.869 | 1.546 / 56.1 | element 7, asphere |
| 13 | 13.12 | 11.763 | air | asphere |
| 14 | infinity | 0.11 | 1.519 / 64.2 | filter or cover glass |
| 15 | infinity | 0.719 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.73713 | 3.7293E-05 | -1.3205E-07 | -7.7546E-08 | -6.5428E-09 | -4.9707E-10 | -3.133E-11 | -2.2801E-12 | -2.11E-13 | -2.0935E-14 |
| 5 | -3.2661 | 1.4393E-04 | -1.4905E-06 | -1.1906E-07 | -1.0727E-08 | -1.0273E-09 | -8.8556E-11 | -6.2404E-12 | -3.1669E-13 | 6.5628E-15 |
| 6 | -85.696 | -2.4483E-04 | 8.9417E-06 | 3.3652E-08 | -3.468E-10 | -3.0278E-11 | 1.1227E-11 | 5.6861E-13 | -5.7758E-14 | -5.5717E-14 |
| 7 | 0.37327 | -4.4303E-04 | 5.7595E-06 | -4.7682E-08 | 3.054E-08 | 2.0416E-09 | 1.6373E-10 | -7.6874E-13 | -6.5107E-13 | -1.8042E-13 |
| 8 | 0.41164 | -3.8384E-04 | 6.445E-06 | -2.24E-07 | 1.8331E-07 | 2.7228E-08 | 4.7133E-09 | 6.7809E-10 | -2.1905E-11 | -3.7065E-14 |
| 9 | 16.691 | -5.3971E-04 | 3.3824E-05 | -4.9844E-07 | -6.5114E-07 | -7.766E-08 | 1.0802E-09 | 1.1701E-09 | 1.3155E-11 | 4.0034E-13 |
| 10 | 85.47 | -4.3757E-04 | -1.8003E-05 | -3.2489E-06 | -1.0682E-06 | -4.4061E-07 | 1.1319E-09 | 2.7078E-10 | 1.9693E-12 | 2.8994E-13 |
| 11 | 0.19797 | -7.3405E-04 | 3.2494E-06 | -1.6481E-05 | -6.052E-06 | 4.7899E-08 | 1.1422E-09 | 1.4173E-10 | -1.8858E-12 | -6.3273E-12 |
| 12 | -1.1343 | -1.4005E-03 | 2.9837E-06 | -5.6275E-06 | -7.4176E-06 | -3.8499E-08 | -3.2227E-10 | 3.0022E-11 | 7.0949E-12 | 1.5073E-12 |
| 13 | -33.05 | -3.1549E-04 | -8.3033E-05 | -3.4249E-05 | 1.8621E-06 | -6.5323E-08 | -2.5094E-09 | -2.1357E-10 | 8.8699E-12 | 5.0403E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 5.825 deg | 3.201 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
