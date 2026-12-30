# Camera lens, 5 elements, 4.8 mm, f/1.8

- lens: US10746962B2/table-1
- source: US10746962B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: 1.8
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ningbo Sunny Automotive Optech Co., Ltd from the patent "Optical lens". It has 5
elements and 2 aspheric surfaces. The focal length is 4.8 mm at f/1.8, with a half field of 37
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 37 degrees.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.11 | 0.8 | 1.5168 / 64.17 | element 1 |
| 2 | 4.08 | 2.91207 | air |  |
| 3 | 8.68 | 4.53 | 1.8040 / 46.57 | element 2 |
| 4 | -8.99 | 0.3 | air |  |
| 5 | infinity | -0.25 | air |  |
| 6 | 6.94 | 2.9 | 1.8040 / 46.57 | element 3 |
| 7 | -4.2 | 0.6 | 1.8466 / 23.83 | element 4 |
| 8 | 7.95 | 1.142021 | air |  |
| 9 | -3.9 | 1.8 | 1.5119 / 56.29 | element 5, asphere |
| 10 | -2.67 | 0.1 | air | asphere |
| 11 | infinity | 0.55 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 2.956878 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 2.221677 | -6.6961822E-03 | 4.582483E-04 | 3.851286E-04 | -1.4718713E-04 | -3.89594E-05 |
| 10 | 0.08071 | 3.87872E-03 | -4.004942E-04 | 3.734137E-04 | -6.496614E-05 | 7.588872E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.0839 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 3.168352 for the last distance. There the rays do not meet: they come together
  3.0465 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
