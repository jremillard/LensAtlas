# Wide-angle lens, 2 elements, 0.87 mm, f/2.8

- lens: US12174343B2/table-19
- source: US12174343B2
- example: Table 19, in text.md
- type: wide-angle lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.87
- f_number: 2.8
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ikemori; Keiji from the patent "Imaging optical system". It has 2 elements and
6 aspheric surfaces. The focal length is 0.87 mm at f/2.8, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.007 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9021 | 0.23 | 1.54556 | element 1, asphere |
| 2 | 0.6455 | 0.37 | air | asphere |
| 3 | 3 | 0.014 | air |  |
| 4 | 6.40245 | 0.335 | 1.545 / 56 | element 2, asphere |
| 5 | -0.4316 | 0.308 | air | asphere |
| 6 | infinity | 0.306 | 1.63 / 24 | asphere |
| 7 | infinity | 0.033 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.5001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 16.005 | 1.3252E+00 | -1.4936E+00 | -2.1568E-01 | -2.5552E+00 | -1.6221E-06 | -1.4352E-06 |
| 2 | 0.0575 | 3.3222E+00 | 2.9882E+01 | -2.0762E+02 | 1.2585E+03 | 4.9403E-08 | -4.1702E-10 |
| 4 | -90 | -3.422E+00 | 2.9371E+01 | -1.1755E+03 | 5.1917E+03 | -2.0131E-07 | 4.3571E-08 |
| 5 | 0.434 | 5.2549E-01 | -7.1656E+00 | 1.0551E+02 | -6.688E+02 | 2.5494E-08 | -8.0269E-10 |
| 6 | 0 | -5.5175E-01 | -1.8052E+00 | -9.1508E+00 | 4.0814E+00 | -2.3728E-05 | 8.3786E-09 |
| 7 | 0 | 5.3875E-01 | -3.3879E+00 | 3.8628E+00 | -2.2918E+00 | -8.0836E-06 | 3.7892E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.87 | mm | 0.006 | printed | lens table of Table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
