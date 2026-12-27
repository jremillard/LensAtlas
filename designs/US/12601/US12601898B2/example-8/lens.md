# Telephoto lens, 12 elements, 145.51 mm, f/8.27

- lens: US12601898B2/example-8
- source: US12601898B2
- example: Example 8, TABLE-US-00024 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 145.51
- f_number: 8.27
- half_field_deg: 1.99
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements and 2 aspheric surfaces. The focal length is 145.51 mm at f/8.27, with a half field
of 1.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.9947 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.889 | 1.5003 | 1.64769 / 33.84 | element 1 |
| 2 | 110.1558 | 0.0996 | air |  |
| 3 | 16.3772 | 3.4174 | 1.497 / 81.54 | element 2 |
| 4 | -131.3364 | 0.0998 | air |  |
| 5 | -165.4946 | 0.7496 | 1.804 / 46.56 | element 3 |
| 6 | 73.4562 | 1.7591 | air |  |
| 7 | 22.8923 | 0.7496 | 1.95375 / 32.32 | element 4 |
| 8 | 10.7113 | 2.4289 | 1.497 / 81.54 | element 5 |
| 9 | 34.9713 | 1.6409 | air |  |
| 10 | infinity | 2.8502 | air | stop |
| 11 | 48.194 | 0.7496 | 1.497 / 81.54 | element 6 |
| 12 | 25.4164 | 11.062 | air |  |
| 13 | -153.2728 | 1.4995 | 1.71736 / 29.51 | element 7 |
| 14 | -9.7557 | 0.7596 | 1.6968 / 56.2 | element 8 |
| 15 | 21.4924 | 1.679 | air |  |
| 16 | 18.0406 | 4.0098 | 1.60342 / 38.03 | element 9 |
| 17 | -11.991 | 0.75 | 1.755 / 52.34 | element 10 |
| 18 | 51.5332 | 1.4996 | air |  |
| 19 | -158.6476 | 2.0394 | 1.73077 / 40.51 | element 11, asphere |
| 20 | -22.6813 | 6.2159 | air | asphere |
| 21 | -13.0096 | 0.9996 | 1.94595 / 17.98 | element 12 |
| 22 | -24.4761 | 34.8473 | air |  |
| 23 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.117312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 19 | 0 | -2.12053E-05 | 1.8044024E-06 | 9.0456964E-07 | 2.2148081E-08 | -4.7325902E-08 | 6.0374595E-09 | 1.0529713E-10 |
| 20 | 0 | -3.8823667E-05 | 5.9301E-06 | -9.1042134E-07 | 1.7532241E-07 | 1.9758712E-09 | -5.0642656E-09 | 5.4447896E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 19 | -1.0817473E-11 | -2.3351531E-13 | 5.9108346E-15 | 5.8926615E-16 | 2.0548262E-18 | 1.1384101E-21 | -5.0892911E-24 |
| 20 | 1.0840451E-11 | 2.3179875E-13 | -8.0529223E-15 | -8.8052875E-17 | -8.4284292E-18 | -2.487828E-21 | 2.0106766E-23 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 19 | 0 | 0 | 0 |
| 20 | 3.6697955E-25 | -1.6079158E-27 | -3.1199616E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 145.51 | mm | 0.582 | printed | TABLE-US-00024 or the text next to it |
| ih | image height of the chief ray, magnitude | 1.9947 deg | 27.35 | mm | 0.547 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 5.08019). The patent means something else, or the number was misread.
