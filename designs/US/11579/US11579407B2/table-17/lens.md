# Telephoto lens, 3 elements, 34.21 mm, f/3.9

- lens: US11579407B2/table-17
- source: US11579407B2
- example: Table 17, TABLE-US-00017 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.21
- f_number: 3.9
- half_field_deg: 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 3 elements and 4 aspheric surfaces. The focal length is 34.21 mm at f/3.9, with a
half field of 4.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.9 (focal length divided by entrance pupil diameter).
- Half field: 4.5 degrees.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.3508 | 0.3214 | 1.546 / 56.11 | element 1, asphere |
| 2 | -38.9853 | 0.2639 | air | asphere |
| 3 | infinity | 0.025 | air | stop |
| 4 | 95.8168 | 1.1864 | 1.642 / 60.20 | element 2 |
| 5 | -14.3185 | 3.2033 | air |  |
| 6 | -3.7629 | 1.1065 | 1.666 / 20.40 | element 3, asphere |
| 7 | -4.8527 | 7.4775 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 9 | infinity | 22.620663 | air |  |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 95.3334 | 2.3192E-03 | 5.1817E-04 | -1.2642E-04 | 9.9896E-06 | -3.576E-07 | 1.8212E-09 | 3.5403E-10 | -1.3557E-11 | 1.7492E-13 |
| 2 | 65.8266 | 2.8955E-03 | 5.5083E-04 | -1.2274E-04 | 7.242E-06 | 7.211E-08 | -3.1409E-08 | 1.7738E-09 | -4.5708E-11 | 4.7701E-13 |
| 6 | -1.4194 | 4.8022E-03 | 3.2876E-04 | -1.4949E-04 | 2.212E-05 | -1.899E-06 | 1.0311E-07 | -3.5144E-09 | 6.9404E-11 | -6.1258E-13 |
| 7 | -7.5736 | -3.5681E-03 | 1.1586E-03 | -1.9655E-04 | 2.1735E-05 | -1.5978E-06 | 7.8847E-08 | -2.5562E-09 | 5.0255E-11 | -4.6077E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.21 | mm | 0.137 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 11.9905 for the last distance. There the rays do not meet: they come together
  22.6207 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8.
