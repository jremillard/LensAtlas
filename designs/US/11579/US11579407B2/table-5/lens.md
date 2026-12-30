# Telephoto lens, 3 elements, 27.5 mm, f/3.54

- lens: US11579407B2/table-5
- source: US11579407B2
- example: Table 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.5
- f_number: 3.54
- half_field_deg: 5.65
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 3 elements and 4 aspheric surfaces. The focal length is 27.5 mm at f/3.54, with a
half field of 5.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.54 (focal length divided by entrance pupil diameter).
- Half field: 5.65 degrees.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -400.0000 | 0.3 | 1.546 / 56.11 | element 1, asphere |
| 2 | -1497.2681 | 0.6962 | air | asphere |
| 3 | infinity | 0.025 | air | stop |
| 4 | 4.6683 | 1.6791 | 1.666 / 20.40 | element 2, asphere |
| 5 | 3.2023 | 1.3181 | air | asphere |
| 6 | 12.2072 | 1.1815 | 1.642 / 60.20 | element 3 |
| 7 | -22.7174 | 5.6239 | air |  |
| 8 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 9 | infinity | 18.915907 | air |  |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 99 | 1.4997E-03 | 1.5998E-03 | -3.7653E-04 | 3.8689E-05 | -1.217E-06 | -1.3425E-07 | 1.5738E-08 | -6.3833E-10 | 9.5334E-12 |
| 2 | 99 | 5.1692E-04 | 2.5014E-03 | -5.9174E-04 | 6.659E-05 | -3.0652E-06 | -1.0706E-07 | 1.9882E-08 | -8.9467E-10 | 1.4168E-11 |
| 4 | -3.554 | 4.182E-04 | 7.7404E-04 | -2.2635E-04 | 3.5778E-05 | -3.4967E-06 | 2.1543E-07 | -8.1367E-09 | 1.7186E-10 | -1.554E-12 |
| 5 | -1.0613 | -3.1286E-03 | 5.4574E-04 | -1.4096E-04 | 2.5731E-05 | -3.0101E-06 | 2.2157E-07 | -9.8565E-09 | 2.3949E-10 | -2.4061E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 10.1317 for the last distance. There the rays do not meet: they come together
  18.9159 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8.
