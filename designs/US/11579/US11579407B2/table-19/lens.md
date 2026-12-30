# Telephoto lens, 3 elements, 27.84 mm, f/3.54

- lens: US11579407B2/table-19
- source: US11579407B2
- example: Table 19, TABLE-US-00019 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.84
- f_number: 3.54
- half_field_deg: 5.55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 3 elements and 4 aspheric surfaces. The focal length is 27.84 mm at f/3.54, with a
half field of 5.55 degrees.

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
- Half field: 5.55 degrees.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.3645 | 0.3 | 1.546 / 56.11 | element 1, asphere |
| 2 | 44.5756 | 1.6242 | air | asphere |
| 3 | infinity | 0.7592 | air | stop |
| 4 | -13.8106 | 1.2867 | 1.642 / 60.20 | element 2 |
| 5 | -6.5701 | 1.0299 | air |  |
| 6 | -3.3423 | 0.3 | 1.666 / 20.40 | element 3, asphere |
| 7 | -3.8367 | 6.5948 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 9 | infinity | 20.962918 | air |  |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 68.9592 | -2.3836E-03 | 1.6159E-04 | -1.3303E-04 | 4.0147E-05 | -5.9403E-06 | 4.8913E-07 | -2.287E-08 | 5.6775E-10 | -5.8175E-12 |
| 2 | 93.2008 | -1.8978E-03 | 1.8589E-04 | -1.3559E-04 | 4.0602E-05 | -5.9627E-06 | 4.8721E-07 | -2.2584E-08 | 5.5524E-10 | -5.6237E-12 |
| 6 | -1.1642 | 3.9244E-03 | 3.087E-04 | -1.8973E-04 | 3.9973E-05 | -4.8594E-06 | 3.5312E-07 | -1.4949E-08 | 3.373E-10 | -3.1038E-12 |
| 7 | -4.3958 | -3.3631E-03 | 1.109E-03 | -2.6122E-04 | 4.2868E-05 | -4.6287E-06 | 3.1388E-07 | -1.2719E-08 | 2.7956E-10 | -2.5478E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.84 | mm | 0.111 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 11.1078 for the last distance. There the rays do not meet: they come together
  20.9629 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8.
