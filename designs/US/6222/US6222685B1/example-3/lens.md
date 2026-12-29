# Camera lens, 5 elements, 6.19 mm, f/2.8

- lens: US6222685B1/example-3
- source: US6222685B1
- example: Example 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.19
- f_number: 2.8
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 5 elements and
2 aspheric surfaces. The focal length is 6.19 mm at f/2.8, with a half field of 30.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.3581 | 2.21428 | 1.713 / 53.9 | element 1, asphere |
| 2 | 4.4127 | 3.5 | air | asphere |
| 3 | 8.535 | 2.2869 | 1.84666 / 23.8 | element 2 |
| 4 | 21.4017 | 5.34537 | air |  |
| 5 | -24.749 | 1.32603 | 1.84666 / 23.8 | element 3 |
| 6 | 6.9491 | 2.74343 | 1.6968 / 55.5 | element 4 |
| 7 | -8.4993 | 0.20001 | air |  |
| 8 | 11.7674 | 2.07174 | 1.835 / 43 | element 5 |
| 9 | -85.006 | 3 | air |  |
| 10 | infinity | 4.328 | 1.51633 / 64.1 |  |
| 11 | infinity | 3.528521 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.638107E-04 | -1.227603E-05 | 1.150956E-07 | 3.479994E-10 |
| 2 | 0 | 1.276096E-03 | 6.582005E-06 | -1.39486E-09 | -5.924202E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.19 | mm | 0.0248 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
